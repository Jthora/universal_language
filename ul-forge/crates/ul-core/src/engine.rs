//! The M2 engine, v1 — interaction-net reduction over port-graphs whose agents are rotations
//! with a marked dart (spec/engine-core.md; notes 051 and 057).
//!
//! Meaning as behavior: a program's meaning is what it does under local rewriting, and the only
//! rewrites are on ACTIVE PAIRS — two agents connected principal-to-principal (Lafont 1990, via
//! Gay 1991: "two agents can only interact if they are connected by their principal ports").
//!
//! The linear discipline is enforced STRUCTURALLY, not by convention: rule registration rejects
//! any right-hand side that drops or duplicates a wire (`Rule::validate`). Copying and deleting
//! exist only as explicit agents a system defines — the no-free-copy / no-free-delete baseline,
//! the linear resource discipline (note 052): nothing is copied or erased for free.
//!
//! Every net exports to the grammar substrate (`Net::to_map`): agents become vertices whose
//! rotation is the port order with the principal first — exactly Gay's serialization of the
//! geometric arrangement — so engine states are checkable by the same validity rules as any
//! other expression.

use crate::map::{CombinatorialMap, Dart};
use std::collections::HashMap;

/// Index into the symbol table.
pub type SymbolId = usize;
/// A port address: `(agent, slot)`, slot 0 being the principal port.
pub type Port = (usize, usize);

/// The reserved interface symbol: arity 0, no rules may be registered on it. Free ports of a net
/// are FREE agents, so the wiring is total and external handles survive rewriting.
pub const FREE: SymbolId = 0;

/// A system: the symbol table and the interaction rules.
#[derive(Debug, Default)]
pub struct System {
    names: Vec<String>,
    /// Auxiliary arity (the principal port is not counted).
    arity: Vec<usize>,
    rules: HashMap<(SymbolId, SymbolId), Rule>,
}

/// One side of a rule's right-hand-side connection.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub enum RPort {
    /// Index into the freed interface: the LHS pair's auxiliary ports, first agent's in order,
    /// then the second agent's.
    Iface(usize),
    /// `(rhs agent index, slot)` — slot 0 is the principal.
    New(usize, usize),
}

/// An interaction rule for an active pair `(a, b)`: the replacement agents and the complete
/// rewiring. Linearity is checked at registration: every interface index and every slot of every
/// replacement agent must be used exactly once.
#[derive(Debug, Clone)]
pub struct Rule {
    pub rhs_agents: Vec<SymbolId>,
    pub links: Vec<(RPort, RPort)>,
}

impl System {
    pub fn new() -> Self {
        let mut s = System::default();
        s.names.push("FREE".into());
        s.arity.push(0);
        s
    }

    /// Declare a symbol with the given auxiliary arity.
    pub fn symbol(&mut self, name: &str, aux_arity: usize) -> SymbolId {
        self.names.push(name.into());
        self.arity.push(aux_arity);
        self.names.len() - 1
    }

    pub fn arity(&self, s: SymbolId) -> usize {
        self.arity[s]
    }

    /// Register the rule for the active pair `(a, b)`. Rejects rules on FREE and any RHS that
    /// violates linearity — dropping a wire (free delete) or using one twice (free copy). Four
    /// more checks keep the result a function of the net alone: an unknown symbol answers `Err`;
    /// a right-hand side holds no FREE agent, so an interaction never grows the interface; each
    /// unordered pair of symbols takes at most one rule; and a rule pairing a symbol with itself
    /// is unchanged when its two agents are swapped, so which of two alike agents was made first
    /// never reaches the result.
    pub fn rule(&mut self, a: SymbolId, b: SymbolId, rule: Rule) -> Result<(), String> {
        let known = self.names.len();
        for s in [a, b].iter().chain(rule.rhs_agents.iter()) {
            if *s >= known {
                return Err(format!("unknown symbol {s}: {known} symbols are declared"));
            }
        }
        if a == FREE || b == FREE {
            return Err("FREE is an interface, not an agent: no rules".into());
        }
        if rule.rhs_agents.contains(&FREE) {
            return Err(
                "FREE in a right-hand side: an interaction does not add to the interface".into(),
            );
        }
        if self.rules.contains_key(&(a, b)) || self.rules.contains_key(&(b, a)) {
            return Err(format!(
                "a rule for ({}, {}) is already registered: one rule per unordered pair",
                self.names[a], self.names[b]
            ));
        }
        let iface_total = self.arity[a] + self.arity[b];
        let mut iface_used = vec![0usize; iface_total];
        let mut slot_used: Vec<Vec<usize>> = rule
            .rhs_agents
            .iter()
            .map(|&s| vec![0usize; self.arity[s] + 1])
            .collect();
        for (p, q) in &rule.links {
            for side in [p, q] {
                match *side {
                    RPort::Iface(i) => {
                        if i >= iface_total {
                            return Err(format!("interface index {i} out of range"));
                        }
                        iface_used[i] += 1;
                    }
                    RPort::New(t, s) => {
                        if t >= slot_used.len() || s >= slot_used[t].len() {
                            return Err(format!("rhs port ({t},{s}) out of range"));
                        }
                        slot_used[t][s] += 1;
                    }
                }
            }
        }
        for (i, &n) in iface_used.iter().enumerate() {
            if n == 0 {
                return Err(format!("linearity: interface {i} dropped — no free delete"));
            }
            if n > 1 {
                return Err(format!(
                    "linearity: interface {i} used {n} times — no free copy"
                ));
            }
        }
        for (t, slots) in slot_used.iter().enumerate() {
            for (s, &n) in slots.iter().enumerate() {
                if n != 1 {
                    return Err(format!("linearity: rhs port ({t},{s}) used {n} times"));
                }
            }
        }
        if a == b && !unchanged_by_swap(&rule, self.arity[a]) {
            return Err(format!(
                "the rule for ({0}, {0}) changes when its two agents are swapped: the result \
                 would depend on which agent was made first",
                self.names[a]
            ));
        }
        self.rules.insert((a, b), rule);
        Ok(())
    }
}

/// Whether a rule for a symbol paired with itself is unchanged when its two agents are swapped.
/// Swapping exchanges the two halves of the interface (index `i` with `i + n`, `n` the symbol's
/// auxiliary arity); the rule is unchanged when some renumbering of its right-hand-side agents,
/// symbol for symbol, carries the swapped links onto the links as written.
fn unchanged_by_swap(rule: &Rule, n: usize) -> bool {
    let mut partner: HashMap<RPort, RPort> = HashMap::new();
    for &(p, q) in &rule.links {
        partner.insert(p, q);
        partner.insert(q, p);
    }
    let image = |p: RPort, pi: &[Option<usize>]| -> Option<RPort> {
        match p {
            RPort::Iface(i) => Some(RPort::Iface(if i < n { i + n } else { i - n })),
            RPort::New(t, s) => pi[t].map(|u| RPort::New(u, s)),
        }
    };
    let consistent = |pi: &[Option<usize>]| -> bool {
        rule.links
            .iter()
            .all(|&(p, q)| match (image(p, pi), image(q, pi)) {
                (Some(fp), Some(fq)) => partner.get(&fp) == Some(&fq),
                _ => true,
            })
    };
    fn search(
        t: usize,
        agents: &[SymbolId],
        pi: &mut Vec<Option<usize>>,
        taken: &mut Vec<bool>,
        consistent: &dyn Fn(&[Option<usize>]) -> bool,
    ) -> bool {
        if t == agents.len() {
            return consistent(pi);
        }
        for u in 0..agents.len() {
            if taken[u] || agents[u] != agents[t] {
                continue;
            }
            pi[t] = Some(u);
            taken[u] = true;
            if consistent(pi) && search(t + 1, agents, pi, taken, consistent) {
                return true;
            }
            pi[t] = None;
            taken[u] = false;
        }
        false
    }
    let k = rule.rhs_agents.len();
    let mut pi = vec![None; k];
    let mut taken = vec![false; k];
    search(0, &rule.rhs_agents, &mut pi, &mut taken, &consistent)
}

/// A net: agents (tombstoned on rewrite, ids stable), a total symmetric wiring, and the count of
/// closed wires that carry no agent. A closed wire is what a fold leaves when it closes with no
/// end: a run with no end and nothing on it, which no port can hold.
#[derive(Debug, Default, Clone, PartialEq)]
pub struct Net {
    agents: Vec<Option<SymbolId>>,
    partner: HashMap<Port, Port>,
    closed: usize,
}

impl Net {
    pub fn new() -> Self {
        Net::default()
    }

    pub fn add(&mut self, symbol: SymbolId) -> usize {
        self.agents.push(Some(symbol));
        self.agents.len() - 1
    }

    /// A FREE agent: a stable external handle. Its single port is slot 0.
    pub fn free_port(&mut self) -> usize {
        self.add(FREE)
    }

    pub fn wire(&mut self, p: Port, q: Port) {
        self.partner.insert(p, q);
        self.partner.insert(q, p);
    }

    pub fn symbol_of(&self, agent: usize) -> Option<SymbolId> {
        self.agents.get(agent).copied().flatten()
    }

    /// How many agent ids have been issued, live and rewritten: every id lies below it.
    pub fn agent_count(&self) -> usize {
        self.agents.len()
    }

    pub fn live_agents(&self) -> usize {
        self.agents.iter().flatten().filter(|&&s| s != FREE).count()
    }

    /// Closed wires with no agent on them: each is a fold that closed with no end.
    pub fn closed_wires(&self) -> usize {
        self.closed
    }

    /// Active pairs: wires joining two principal ports of live, non-FREE agents.
    pub fn active_pairs(&self, sys: &System) -> Vec<(usize, usize)> {
        let mut out = Vec::new();
        for (&(a, sa), &(b, sb)) in &self.partner {
            if sa == 0 && sb == 0 && a < b {
                if let (Some(x), Some(y)) = (self.symbol_of(a), self.symbol_of(b)) {
                    if x != FREE
                        && y != FREE
                        && (sys.rules.contains_key(&(x, y)) || sys.rules.contains_key(&(y, x)))
                    {
                        out.push((a, b));
                    }
                }
            }
        }
        out.sort_unstable();
        out
    }

    /// Apply the registered rule to the active pair `(a, b)`. Local: only the pair and its
    /// immediate wiring change.
    pub fn apply(&mut self, sys: &System, a: usize, b: usize) -> Result<(), String> {
        let (sa, sb) = (
            self.symbol_of(a).ok_or("dead agent")?,
            self.symbol_of(b).ok_or("dead agent")?,
        );
        // orientation: interface = first agent's aux then second's, per the registered order
        let (first, second, rule) = if let Some(r) = sys.rules.get(&(sa, sb)) {
            (a, b, r.clone())
        } else if let Some(r) = sys.rules.get(&(sb, sa)) {
            (b, a, r.clone())
        } else {
            return Err(format!(
                "no rule for ({}, {})",
                sys.names[sa], sys.names[sb]
            ));
        };
        let (sf, ss) = (
            self.symbol_of(first).unwrap(),
            self.symbol_of(second).unwrap(),
        );

        // the freed interface: what each auxiliary port was wired to
        let arity_first = sys.arity(sf);
        let mut iface: Vec<Port> = Vec::new();
        for s in 1..=arity_first {
            iface.push(self.partner[&(first, s)]);
        }
        for s in 1..=sys.arity(ss) {
            iface.push(self.partner[&(second, s)]);
        }
        // An interface wire may run from one auxiliary port of the pair to another: a loop on one
        // agent, or a wire between the two. Its far end is then another interface index rather
        // than a port outside the pair, and whatever the rule joins to its two ends must be joined
        // to each other directly once the pair is gone.
        let inner: Vec<Option<usize>> = iface
            .iter()
            .map(|&(agent, slot)| {
                if agent == first && slot >= 1 {
                    Some(slot - 1)
                } else if agent == second && slot >= 1 {
                    Some(arity_first + slot - 1)
                } else {
                    None
                }
            })
            .collect();

        // remove the pair
        for agent in [first, second] {
            let ar = sys.arity(self.symbol_of(agent).unwrap());
            for s in 0..=ar {
                if let Some(p) = self.partner.remove(&(agent, s)) {
                    self.partner.remove(&p);
                }
            }
            self.agents[agent] = None;
        }

        // instantiate the right-hand side
        let fresh: Vec<usize> = rule.rhs_agents.iter().map(|&s| self.add(s)).collect();
        // Registration made every endpoint appear in exactly one link, so each has one partner.
        let mut joined: HashMap<RPort, RPort> = HashMap::new();
        for &(p, q) in &rule.links {
            joined.insert(p, q);
            joined.insert(q, p);
        }
        // From an endpoint, follow the rule's link, then any old wire that ran between two
        // auxiliary ports of the pair (a fold), until the path reaches a new port or a port
        // outside the pair. Every new port and every outside port is one end of one such path,
        // and every port of the pair the paths pass through is marked.
        let mut passed = vec![false; iface.len()];
        let mut far_end = |start: RPort| -> Port {
            let mut cur = joined[&start];
            loop {
                match cur {
                    RPort::New(t, s) => return (fresh[t], s),
                    RPort::Iface(i) => match inner[i] {
                        None => return iface[i],
                        Some(j) => {
                            passed[i] = true;
                            passed[j] = true;
                            cur = joined[&RPort::Iface(j)];
                        }
                    },
                }
            }
        };
        for (t, &sym) in rule.rhs_agents.iter().enumerate() {
            for s in 0..=sys.arity(sym) {
                let far = far_end(RPort::New(t, s));
                self.wire((fresh[t], s), far);
            }
        }
        for (i, pair_port) in inner.iter().enumerate() {
            if pair_port.is_none() {
                let far = far_end(RPort::Iface(i));
                self.wire(iface[i], far);
            }
        }
        // What no path passed through closes on itself: the rule's links and the fold's wires
        // alternate around it with no end. Each such cycle is one closed wire with no agent.
        for start in 0..iface.len() {
            if passed[start] || inner[start].is_none() {
                continue;
            }
            self.closed += 1;
            let mut i = start;
            for _ in 0..iface.len() {
                let j = inner[i].expect("a port on a closed wire is wired into the pair");
                passed[i] = true;
                passed[j] = true;
                match joined[&RPort::Iface(j)] {
                    RPort::Iface(k) if k == start => break,
                    RPort::Iface(k) => i = k,
                    RPort::New(..) => unreachable!("a path with an end was followed above"),
                }
            }
        }
        Ok(())
    }

    /// Reduce to normal form. Returns the number of interactions. Strong confluence makes the
    /// scan order irrelevant to the result and to the number of interactions —
    /// `reduction_order_does_not_change_the_answer` and
    /// `reduction_order_does_not_change_the_number_of_interactions` check this rather than assume
    /// it. A net with no normal form keeps this loop running: `a_net_need_not_end`.
    pub fn normalize(&mut self, sys: &System) -> usize {
        let mut steps = 0;
        loop {
            let pairs = self.active_pairs(sys);
            match pairs.first() {
                None => return steps,
                Some(&(a, b)) => {
                    self.apply(sys, a, b).expect("active pair must have a rule");
                    steps += 1;
                }
            }
        }
    }

    /// Reduce to normal form within `budget` interactions: `Some(steps)` when the net reaches
    /// normal form, `None` when the budget runs out first. An interaction system need not
    /// terminate, so a comparison of normal forms asks for this rather than [`Net::normalize`].
    pub fn normalize_within(&mut self, sys: &System, budget: usize) -> Option<usize> {
        let mut steps = 0;
        loop {
            let pairs = self.active_pairs(sys);
            match pairs.first() {
                None => return Some(steps),
                Some(&(a, b)) => {
                    if steps == budget {
                        return None;
                    }
                    self.apply(sys, a, b).expect("active pair must have a rule");
                    steps += 1;
                }
            }
        }
    }

    /// The net as a map with a label on every dart: the agent's symbol and the port the dart
    /// leaves from (`Add.0` is an `Add`'s principal port), and FREE agents numbered in the order
    /// of their ids (`FREE:0.0`, `FREE:1.0`, ...), so the interface keeps its order. The map's
    /// labelled canonical code then reads the net up to renumbering its agents and wires, with
    /// the principal port of every agent kept apart from its auxiliary ports, which a rotation
    /// alone, being cyclic, would not keep.
    pub fn to_labelled_map(&self, sys: &System) -> (CombinatorialMap, Vec<String>) {
        let mut ports: Vec<(Port, Port)> = self
            .partner
            .iter()
            .filter(|(p, q)| p < q)
            .map(|(&p, &q)| (p, q))
            .collect();
        ports.sort_unstable();
        let mut dart_of: HashMap<Port, Dart> = HashMap::new();
        for (e, (p, q)) in ports.iter().enumerate() {
            dart_of.insert(*p, 2 * e);
            dart_of.insert(*q, 2 * e + 1);
        }
        let n_darts = 2 * ports.len();
        let mut labels = vec![String::new(); n_darts];
        let mut rotations: Vec<(String, Vec<Dart>)> = Vec::new();
        let mut free_rank = 0usize;
        for (id, sym) in self.agents.iter().enumerate() {
            let Some(sym) = *sym else { continue };
            let name = if sym == FREE {
                free_rank += 1;
                format!("FREE:{}", free_rank - 1)
            } else {
                sys.names[sym].clone()
            };
            let mut darts = Vec::new();
            for s in 0..=sys.arity(sym) {
                if let Some(&d) = dart_of.get(&(id, s)) {
                    labels[d] = format!("{name}.{s}");
                    darts.push(d);
                }
            }
            if !darts.is_empty() {
                rotations.push((format!("{name}#{id}"), darts));
            }
        }
        (CombinatorialMap::from_rotations(rotations, n_darts), labels)
    }

    /// Export to the grammar substrate: agents become vertices, each wire an edge, and each
    /// vertex's rotation is its port order **principal first** — Gay's serialization of the
    /// geometric arrangement. The exported map answers to the same W1/W2 validity as any
    /// expression. A closed wire with no agent holds no port and stands at no vertex, so the map
    /// leaves it out; [`Net::closed_wires`] counts it.
    pub fn to_map(&self, sys: &System) -> CombinatorialMap {
        // number the wires: each unordered port pair is one edge
        let mut edge_of: HashMap<Port, Dart> = HashMap::new();
        let mut next_edge = 0usize;
        for (&p, &q) in &self.partner {
            if p < q {
                edge_of.insert(p, 2 * next_edge);
                edge_of.insert(q, 2 * next_edge + 1);
                next_edge += 1;
            }
        }
        let mut rotations: Vec<(String, Vec<Dart>)> = Vec::new();
        for (id, sym) in self.agents.iter().enumerate() {
            let Some(sym) = *sym else { continue };
            let mut darts = Vec::new();
            for s in 0..=sys.arity(sym) {
                if let Some(&d) = edge_of.get(&(id, s)) {
                    darts.push(d);
                }
            }
            if !darts.is_empty() {
                rotations.push((format!("{}#{id}", sys.names[sym]), darts));
            }
        }
        CombinatorialMap::from_rotations(rotations, 2 * next_edge)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// The unary-arithmetic system from the primary read (Gay 1991 §1): symbols Z, S, Add and
    /// the two rules for addition, plus explicit Erase and Dup — deletion and copying as agents.
    fn arithmetic() -> (System, SymbolId, SymbolId, SymbolId, SymbolId, SymbolId) {
        let mut sys = System::new();
        let z = sys.symbol("Z", 0);
        let s = sys.symbol("S", 1);
        let add = sys.symbol("Add", 2); // aux: [y, result]
        let erase = sys.symbol("Erase", 0);
        let dup = sys.symbol("Dup", 2);

        // Add(u,y,x), Z(u) -> x-y : the pass-through wire
        sys.rule(
            add,
            z,
            Rule {
                rhs_agents: vec![],
                links: vec![(RPort::Iface(0), RPort::Iface(1))],
            },
        )
        .unwrap();
        // Add(u,y,x), S(u,zp) -> S(x,w), Add(zp,y,w)
        sys.rule(
            add,
            s,
            Rule {
                rhs_agents: vec![s, add],
                links: vec![
                    (RPort::New(0, 0), RPort::Iface(1)), // S' principal — old result x
                    (RPort::New(0, 1), RPort::New(1, 2)), // S' aux — Add' result w
                    (RPort::New(1, 0), RPort::Iface(2)), // Add' principal — S's old aux zp
                    (RPort::New(1, 1), RPort::Iface(0)), // Add' y — old y
                ],
            },
        )
        .unwrap();
        // Erase, Z -> (nothing)
        sys.rule(
            erase,
            z,
            Rule {
                rhs_agents: vec![],
                links: vec![],
            },
        )
        .unwrap();
        // Erase, S(zp) -> Erase'(zp)
        sys.rule(
            erase,
            s,
            Rule {
                rhs_agents: vec![erase],
                links: vec![(RPort::New(0, 0), RPort::Iface(0))],
            },
        )
        .unwrap();
        // Dup(a,b), Z -> Z,Z
        sys.rule(
            dup,
            z,
            Rule {
                rhs_agents: vec![z, z],
                links: vec![
                    (RPort::New(0, 0), RPort::Iface(0)),
                    (RPort::New(1, 0), RPort::Iface(1)),
                ],
            },
        )
        .unwrap();
        // Dup(a,b), S(zp) -> S(a,w1), S(b,w2), Dup(zp,w1,w2)
        sys.rule(
            dup,
            s,
            Rule {
                rhs_agents: vec![s, s, dup],
                links: vec![
                    (RPort::New(0, 0), RPort::Iface(0)),
                    (RPort::New(1, 0), RPort::Iface(1)),
                    (RPort::New(0, 1), RPort::New(2, 1)),
                    (RPort::New(1, 1), RPort::New(2, 2)),
                    (RPort::New(2, 0), RPort::Iface(2)),
                ],
            },
        )
        .unwrap();
        (sys, z, s, add, erase, dup)
    }

    /// Build the unary numeral n; returns the port to wire (the outermost principal).
    fn num(net: &mut Net, z: SymbolId, s: SymbolId, n: usize) -> Port {
        let zid = net.add(z);
        let mut out: Port = (zid, 0);
        for _ in 0..n {
            let sid = net.add(s);
            net.wire((sid, 1), out);
            out = (sid, 0);
        }
        out
    }

    /// Read a unary numeral starting from a FREE handle.
    fn read_num(net: &Net, sys: &System, free_agent: usize, s: SymbolId, z: SymbolId) -> usize {
        let mut count = 0;
        let mut p = net.partner[&(free_agent, 0)];
        loop {
            let sym = net.symbol_of(p.0).expect("live agent");
            if sym == s {
                count += 1;
                p = net.partner[&(p.0, 1)];
            } else {
                assert_eq!(sym, z, "numeral must end in Z");
                assert_eq!(sys.arity(z), 0);
                return count;
            }
        }
    }

    #[test]
    fn two_plus_two_reduces_to_four() {
        let (sys, z, s, add, ..) = arithmetic();
        let mut net = Net::new();
        let a = num(&mut net, z, s, 2);
        let b = num(&mut net, z, s, 2);
        let adder = net.add(add);
        let result = net.free_port();
        net.wire((adder, 0), a); // principal meets the first numeral: the active pair
        net.wire((adder, 1), b); // y — passive
        net.wire((adder, 2), (result, 0));
        let steps = net.normalize(&sys);
        assert_eq!(steps, 3, "S, S, then Z");
        assert_eq!(read_num(&net, &sys, result, s, z), 4);
    }

    #[test]
    fn deletion_is_an_agent_not_an_ambient_right() {
        let (sys, z, s, _, erase, _) = arithmetic();
        let mut net = Net::new();
        let n = num(&mut net, z, s, 3);
        let e = net.add(erase);
        net.wire((e, 0), n);
        net.normalize(&sys);
        assert_eq!(
            net.live_agents(),
            0,
            "the numeral is consumed step by step, explicitly"
        );
    }

    #[test]
    fn copying_is_an_agent_not_an_ambient_right() {
        let (sys, z, s, _, _, dup) = arithmetic();
        let mut net = Net::new();
        let n = num(&mut net, z, s, 3);
        let d = net.add(dup);
        let out1 = net.free_port();
        let out2 = net.free_port();
        net.wire((d, 0), n);
        net.wire((d, 1), (out1, 0));
        net.wire((d, 2), (out2, 0));
        net.normalize(&sys);
        assert_eq!(read_num(&net, &sys, out1, s, z), 3);
        assert_eq!(read_num(&net, &sys, out2, s, z), 3);
    }

    #[test]
    fn linearity_is_enforced_at_registration() {
        let mut sys = System::new();
        let a = sys.symbol("A", 1);
        let b = sys.symbol("B", 1);
        // dropping interface 1: free delete — refused
        let drop = Rule {
            rhs_agents: vec![],
            links: vec![(RPort::Iface(0), RPort::Iface(0))],
        };
        let err = sys.rule(a, b, drop).unwrap_err();
        assert!(err.contains("no free copy") || err.contains("linearity"));
        // using interface 0 twice: free copy — refused
        let copy = Rule {
            rhs_agents: vec![],
            links: vec![
                (RPort::Iface(0), RPort::Iface(1)),
                (RPort::Iface(0), RPort::Iface(1)),
            ],
        };
        assert!(sys.rule(a, b, copy).is_err());
    }

    #[test]
    fn reduction_order_does_not_change_the_answer() {
        let (sys, z, s, add, ..) = arithmetic();
        let build = |net: &mut Net| {
            let mut results = Vec::new();
            for _ in 0..2 {
                let a = num(net, z, s, 2);
                let b = num(net, z, s, 1);
                let adder = net.add(add);
                let r = net.free_port();
                net.wire((adder, 0), a);
                net.wire((adder, 1), b);
                net.wire((adder, 2), (r, 0));
                results.push(r);
            }
            results
        };
        // left-to-right
        let mut n1 = Net::new();
        let r1 = build(&mut n1);
        n1.normalize(&sys);
        // right-to-left, one manual step at a time
        let mut n2 = Net::new();
        let r2 = build(&mut n2);
        loop {
            let pairs = n2.active_pairs(&sys);
            match pairs.last() {
                None => break,
                Some(&(a, b)) => n2.apply(&sys, a, b).unwrap(),
            }
        }
        for (x, y) in r1.iter().zip(r2.iter()) {
            assert_eq!(
                read_num(&n1, &sys, *x, s, z),
                read_num(&n2, &sys, *y, s, z),
                "strong confluence: same normal form either way"
            );
        }
    }

    #[test]
    fn every_net_state_is_a_valid_map_with_principal_first_rotations() {
        let (sys, z, s, add, ..) = arithmetic();
        let mut net = Net::new();
        let a = num(&mut net, z, s, 2);
        let b = num(&mut net, z, s, 2);
        let adder = net.add(add);
        let result = net.free_port();
        net.wire((adder, 0), a);
        net.wire((adder, 1), b);
        net.wire((adder, 2), (result, 0));

        // before reduction
        let m0 = net.to_map(&sys);
        assert!(
            m0.validate().is_ok(),
            "a program is a well-formed expression"
        );
        assert_eq!(m0.components(), 1);

        // after every step, still a valid expression
        while let Some(&(x, y)) = net.active_pairs(&sys).first() {
            net.apply(&sys, x, y).unwrap();
            let m = net.to_map(&sys);
            assert!(
                m.validate().is_ok(),
                "every intermediate state is a valid map"
            );
        }
        let mf = net.to_map(&sys);
        assert!(mf.validate().is_ok());
        // normal form of 2+2: Z, 4×S, one FREE handle -> 6 vertices, 5 edges, a path
        assert_eq!(mf.vertices().len(), 6);
        assert_eq!(mf.edge_count(), 5);
        assert_eq!(mf.genus(), Some(0));
    }

    /// Two independent `2 + 1` adders: six interactions whichever active pair is taken first.
    /// With the one-step diamond every maximal reduction has the same length (random descent),
    /// so the scan order may change only the order of the interactions, never their number.
    #[test]
    fn reduction_order_does_not_change_the_number_of_interactions() {
        let (sys, z, s, add, ..) = arithmetic();
        let build = |net: &mut Net| {
            for _ in 0..2 {
                let a = num(net, z, s, 2);
                let b = num(net, z, s, 1);
                let adder = net.add(add);
                let r = net.free_port();
                net.wire((adder, 0), a);
                net.wire((adder, 1), b);
                net.wire((adder, 2), (r, 0));
            }
        };
        let mut counts = Vec::new();
        for pick in 0..3 {
            let mut net = Net::new();
            build(&mut net);
            let mut steps = 0;
            loop {
                let pairs = net.active_pairs(&sys);
                if pairs.is_empty() {
                    break;
                }
                let k = match pick {
                    0 => 0,
                    1 => pairs.len() - 1,
                    _ => pairs.len() / 2,
                };
                net.apply(&sys, pairs[k].0, pairs[k].1).unwrap();
                steps += 1;
            }
            counts.push(steps);
        }
        assert_eq!(counts, vec![6, 6, 6], "first, last and middle pair first");
    }

    /// The interaction combinators of Lafont (1997): a constructor γ, a duplicator δ and an
    /// eraser ε, with six rules. In the term notation δ[x,y] ⋈ δ[x,y] joins the two δ's ports
    /// in order and γ[x,y] ⋈ γ[y,x] joins them crossed; interface indices run over the first
    /// agent's auxiliary ports, then the second's.
    fn combinators() -> (System, SymbolId, SymbolId, SymbolId) {
        let mut sys = System::new();
        let g = sys.symbol("gamma", 2);
        let d = sys.symbol("delta", 2);
        let e = sys.symbol("epsilon", 0);
        let ok = |r: Result<(), String>| r.expect("a combinator rule is linear");
        // annihilation
        ok(sys.rule(
            g,
            g,
            Rule {
                rhs_agents: vec![],
                links: vec![
                    (RPort::Iface(0), RPort::Iface(3)),
                    (RPort::Iface(1), RPort::Iface(2)),
                ],
            },
        ));
        ok(sys.rule(
            d,
            d,
            Rule {
                rhs_agents: vec![],
                links: vec![
                    (RPort::Iface(0), RPort::Iface(2)),
                    (RPort::Iface(1), RPort::Iface(3)),
                ],
            },
        ));
        ok(sys.rule(
            e,
            e,
            Rule {
                rhs_agents: vec![],
                links: vec![],
            },
        ));
        // erasure: an eraser meets an agent with two auxiliary ports and leaves one eraser on each
        for x in [g, d] {
            ok(sys.rule(
                x,
                e,
                Rule {
                    rhs_agents: vec![e, e],
                    links: vec![
                        (RPort::New(0, 0), RPort::Iface(0)),
                        (RPort::New(1, 0), RPort::Iface(1)),
                    ],
                },
            ));
        }
        // commutation: γ(x1,x2) ⋈ δ(y1,y2) leaves a δ on each of x1, x2 and a γ on each of y1,
        // y2, every new δ joined to every new γ
        ok(sys.rule(
            g,
            d,
            Rule {
                rhs_agents: vec![d, d, g, g],
                links: vec![
                    (RPort::New(0, 0), RPort::Iface(0)),
                    (RPort::New(1, 0), RPort::Iface(1)),
                    (RPort::New(2, 0), RPort::Iface(2)),
                    (RPort::New(3, 0), RPort::Iface(3)),
                    (RPort::New(0, 1), RPort::New(2, 1)),
                    (RPort::New(0, 2), RPort::New(3, 1)),
                    (RPort::New(1, 1), RPort::New(2, 2)),
                    (RPort::New(1, 2), RPort::New(3, 2)),
                ],
            },
        ));
        (sys, g, d, e)
    }

    /// No wire may end on a port of an agent that has been rewritten away.
    fn no_wire_touches_a_removed_agent(net: &Net) -> bool {
        net.partner.keys().all(|&(agent, _)| net.symbol_of(agent).is_some())
    }

    #[test]
    fn the_interaction_combinators_pass_the_linear_registration() {
        let (sys, g, d, e) = combinators();
        for (a, b) in [(g, g), (d, d), (e, e), (g, e), (d, e), (g, d)] {
            assert!(sys.rules.contains_key(&(a, b)), "six rules registered");
        }
        assert_eq!(sys.rules.len(), 6);
    }

    /// An eraser meets γ1, whose auxiliary ports hold γ2 and δ, each closed by two erasers.
    /// Erasure travels down the tree and the erasers it leaves annihilate in pairs: three
    /// erasures and four ε ⋈ ε, seven interactions, and nothing is left.
    #[test]
    fn the_eraser_consumes_a_combinator_net() {
        let (sys, g, d, e) = combinators();
        let mut net = Net::new();
        let top = net.add(e);
        let g1 = net.add(g);
        let g2 = net.add(g);
        let dd = net.add(d);
        net.wire((top, 0), (g1, 0));
        net.wire((g1, 1), (g2, 0));
        net.wire((g1, 2), (dd, 0));
        for x in [g2, dd] {
            for s in 1..=2 {
                let leaf = net.add(e);
                net.wire((x, s), (leaf, 0));
            }
        }
        assert_eq!(net.normalize(&sys), 7);
        assert_eq!(net.live_agents(), 0);
        assert!(no_wire_touches_a_removed_agent(&net));
    }

    /// γ ⋈ δ with γ's auxiliary port k wired to δ's auxiliary port k: every interface wire of the
    /// pair runs back into the pair. Commutation then joins each new δ to a new γ principal to
    /// principal, so one interaction leaves four agents in two active pairs.
    #[test]
    fn an_active_pair_wired_to_itself_rewires_through_its_own_loops() {
        let (sys, g, d, _) = combinators();
        let mut net = Net::new();
        let a = net.add(g);
        let b = net.add(d);
        net.wire((a, 0), (b, 0));
        net.wire((a, 1), (b, 1));
        net.wire((a, 2), (b, 2));
        net.apply(&sys, a, b).unwrap();
        assert!(
            no_wire_touches_a_removed_agent(&net),
            "the loops are followed through, not left pointing at the removed pair"
        );
        assert_eq!(net.live_agents(), 4);
        assert_eq!(net.active_pairs(&sys).len(), 2);
        assert!(net.to_map(&sys).validate().is_ok());
    }

    /// γ ⋈ γ where each γ's two auxiliary ports are wired to each other: the annihilation leaves
    /// only a closed loop of wire with no agent on it. No port holds it, and the net counts it as
    /// one closed wire, as the interaction-net model keeps it.
    #[test]
    fn a_pair_whose_loops_close_on_themselves_leaves_one_closed_wire() {
        let (sys, g, ..) = combinators();
        let mut net = Net::new();
        let a = net.add(g);
        let b = net.add(g);
        net.wire((a, 0), (b, 0));
        net.wire((a, 1), (a, 2));
        net.wire((b, 1), (b, 2));
        assert_eq!(net.normalize(&sys), 1);
        assert_eq!(net.live_agents(), 0);
        assert!(net.partner.is_empty(), "no port is left wired");
        assert_eq!(net.closed_wires(), 1, "the fold closes with no end: one closed wire");
    }

    /// `Add` on `Z` with its second operand wired to its own result (`0:Z 1:Add | 0.0-1.0
    /// 1.1-1.2`). The rule joins the two operands, which are each other's outside: the fold
    /// closes with no end, and one closed wire is all that is left.
    #[test]
    fn a_fold_that_closes_with_no_end_is_kept_as_a_closed_wire() {
        let (sys, z, _, add, ..) = arithmetic();
        let mut net = Net::new();
        let zero = net.add(z);
        let adder = net.add(add);
        net.wire((zero, 0), (adder, 0));
        net.wire((adder, 1), (adder, 2));
        assert_eq!(net.normalize(&sys), 1);
        assert_eq!(net.live_agents(), 0);
        assert!(net.partner.is_empty());
        assert_eq!(net.closed_wires(), 1);
    }

    /// x = x + 1: `Add` on `S(Z)`, its second operand wired to its own result (`0:Z 1:S 2:Add |
    /// 0.0-1.1 1.0-2.0 2.1-2.2`). Following the fold, the first interaction wires the new `S`'s
    /// principal port to the new `Add`'s second operand, and the second joins them: one `S`
    /// whose principal port is wired to its own auxiliary port, a run with no end, the numeral
    /// that is its own successor.
    #[test]
    fn x_equals_x_plus_one_reduces_to_a_successor_closed_on_itself() {
        let (sys, z, s, add, ..) = arithmetic();
        let mut net = Net::new();
        let zero = net.add(z);
        let one = net.add(s);
        let adder = net.add(add);
        net.wire((zero, 0), (one, 1));
        net.wire((one, 0), (adder, 0));
        net.wire((adder, 1), (adder, 2));
        assert_eq!(net.normalize(&sys), 2);
        assert_eq!(net.live_agents(), 1);
        let last = (0..net.agent_count())
            .find(|&id| net.symbol_of(id) == Some(s))
            .expect("one S is left");
        assert_eq!(net.partner[&(last, 0)], (last, 1), "the S is closed on itself");
        assert_eq!(net.closed_wires(), 0);
        assert!(no_wire_touches_a_removed_agent(&net));
    }

    /// `Dup` on `S(Z)` beside `Add` on `Z` whose second operand and result are `Dup`'s two
    /// outputs (`0:Z 1:S 2:Dup 3:Z 4:Add | 0.0-1.1 1.0-2.0 2.1-4.1 2.2-4.2 3.0-4.0`). Taking the
    /// `Add` first wires `Dup`'s outputs to each other, a fold for the `Dup`. Both orders reach
    /// one normal form: two `S` facing principal to principal, each on its own `Z`.
    #[test]
    fn a_fold_leaves_one_normal_form_whichever_pair_goes_first() {
        let (sys, z, s, add, _, dup) = arithmetic();
        let build = || {
            let mut net = Net::new();
            let z0 = net.add(z);
            let s1 = net.add(s);
            let d2 = net.add(dup);
            let z3 = net.add(z);
            let a4 = net.add(add);
            net.wire((z0, 0), (s1, 1));
            net.wire((s1, 0), (d2, 0));
            net.wire((d2, 1), (a4, 1));
            net.wire((d2, 2), (a4, 2));
            net.wire((z3, 0), (a4, 0));
            net
        };
        let code = |net: &Net| {
            let (m, labels) = net.to_labelled_map(&sys);
            (m.canonical_code_labelled(&labels), net.closed_wires())
        };
        let mut dup_first = build();
        assert_eq!(dup_first.active_pairs(&sys), vec![(1, 2), (3, 4)]);
        dup_first.apply(&sys, 1, 2).unwrap();
        let steps_a = 1 + dup_first.normalize(&sys);
        let mut add_first = build();
        add_first.apply(&sys, 3, 4).unwrap();
        let steps_b = 1 + add_first.normalize(&sys);
        assert_eq!(steps_a, steps_b, "the same number of interactions");
        assert_eq!(code(&dup_first), code(&add_first), "one normal form");
        assert_eq!(dup_first.live_agents(), 4);
        assert!(no_wire_touches_a_removed_agent(&dup_first));
        assert!(no_wire_touches_a_removed_agent(&add_first));
        assert!(add_first.to_map(&sys).validate().is_ok());
    }

    #[test]
    fn one_rule_per_unordered_pair() {
        let mut sys = System::new();
        let a = sys.symbol("A", 0);
        let b = sys.symbol("B", 0);
        let m = sys.symbol("M", 0);
        let vanish = || Rule {
            rhs_agents: vec![],
            links: vec![],
        };
        sys.rule(a, b, vanish()).unwrap();
        let other_way = Rule {
            rhs_agents: vec![m, m],
            links: vec![(RPort::New(0, 0), RPort::New(1, 0))],
        };
        let err = sys.rule(b, a, other_way).unwrap_err();
        assert!(err.contains("one rule per unordered pair"), "{err}");
        assert!(sys.rule(a, b, vanish()).is_err(), "nor the same pair twice");
    }

    #[test]
    fn a_same_kind_rule_is_unchanged_when_its_agents_are_swapped() {
        let mut sys = System::new();
        let a = sys.symbol("A", 1);
        let k = sys.symbol("K", 1);
        let c = sys.symbol("C", 1);
        // (A, A) -> K, principal where the first A's port was wired: swapping the two A's moves it
        let asymmetric = Rule {
            rhs_agents: vec![k],
            links: vec![(RPort::New(0, 0), RPort::Iface(0)), (RPort::New(0, 1), RPort::Iface(1))],
        };
        let err = sys.rule(a, a, asymmetric).unwrap_err();
        assert!(err.contains("swapped"), "{err}");
        // (C, C) joins the two remaining ports: the swap gives the same link
        let joined = Rule {
            rhs_agents: vec![],
            links: vec![(RPort::Iface(0), RPort::Iface(1))],
        };
        sys.rule(c, c, joined).unwrap();
        // the combinators' γ ⋈ γ, δ ⋈ δ and ε ⋈ ε are unchanged by the swap
        let (sys2, ..) = combinators();
        assert_eq!(sys2.rules.len(), 6);
    }

    #[test]
    fn free_in_a_right_hand_side_is_refused() {
        let mut sys = System::new();
        let t = sys.symbol("T", 1);
        let u = sys.symbol("U", 0);
        let grows = Rule {
            rhs_agents: vec![FREE],
            links: vec![(RPort::New(0, 0), RPort::Iface(0))],
        };
        let err = sys.rule(t, u, grows).unwrap_err();
        assert!(err.contains("FREE in a right-hand side"), "{err}");
    }

    #[test]
    fn an_unknown_symbol_is_an_error_not_a_panic() {
        let mut sys = System::new();
        let a = sys.symbol("A", 0);
        let b = sys.symbol("B", 0);
        let unknown_rhs = Rule {
            rhs_agents: vec![99],
            links: vec![],
        };
        let err = sys.rule(a, b, unknown_rhs).unwrap_err();
        assert!(err.contains("unknown symbol 99"), "{err}");
        let empty = Rule {
            rhs_agents: vec![],
            links: vec![],
        };
        assert!(sys.rule(a, 99, empty).unwrap_err().contains("unknown symbol"));
    }

    /// Registration checks linearity and says nothing about ending. A ⋈ B, each with one auxiliary
    /// port held by a free handle, rewrites to a fresh A ⋈ B on the same two handles: the rule is
    /// linear, and after every interaction the net is its starting net again under new agent
    /// names, so no reduction of it ends.
    #[test]
    fn a_net_need_not_end() {
        let mut sys = System::new();
        let a = sys.symbol("A", 1);
        let b = sys.symbol("B", 1);
        sys.rule(
            a,
            b,
            Rule {
                rhs_agents: vec![a, b],
                links: vec![
                    (RPort::New(0, 0), RPort::New(1, 0)),
                    (RPort::New(0, 1), RPort::Iface(0)),
                    (RPort::New(1, 1), RPort::Iface(1)),
                ],
            },
        )
        .expect("the rule is linear");
        let mut net = Net::new();
        let x = net.add(a);
        let y = net.add(b);
        let hx = net.free_port();
        let hy = net.free_port();
        net.wire((x, 0), (y, 0));
        net.wire((x, 1), (hx, 0));
        net.wire((y, 1), (hy, 0));
        for _ in 0..100 {
            let pairs = net.active_pairs(&sys);
            assert_eq!(pairs.len(), 1, "one active pair, as at the start");
            net.apply(&sys, pairs[0].0, pairs[0].1).unwrap();
            // the starting net again: A's free port on hx, B's on hy, A and B face to face
            let pa = net.partner[&(hx, 0)];
            let pb = net.partner[&(hy, 0)];
            assert_eq!((net.symbol_of(pa.0), pa.1), (Some(a), 1));
            assert_eq!((net.symbol_of(pb.0), pb.1), (Some(b), 1));
            assert_eq!(net.partner[&(pa.0, 0)], (pb.0, 0));
            assert_eq!(net.live_agents(), 2);
        }
    }

    /// The γ ⋈ δ loop above, reduced on: each of its first 200 interactions is a commutation that
    /// turns two agents into four and leaves active pairs. By random descent, if this net has a
    /// normal form, every order of reduction takes more than 200 interactions to reach it.
    #[test]
    fn a_combinator_loop_keeps_growing() {
        let (sys, g, d, _) = combinators();
        let mut net = Net::new();
        let a = net.add(g);
        let b = net.add(d);
        net.wire((a, 0), (b, 0));
        net.wire((a, 1), (b, 1));
        net.wire((a, 2), (b, 2));
        for n in 1..=200 {
            let pairs = net.active_pairs(&sys);
            assert!(!pairs.is_empty(), "active pairs remain after {} interactions", n - 1);
            net.apply(&sys, pairs[0].0, pairs[0].1).unwrap();
            assert_eq!(net.live_agents(), 2 + 2 * n, "each interaction is a commutation");
        }
        assert!(!net.active_pairs(&sys).is_empty());
        assert!(no_wire_touches_a_removed_agent(&net));
        assert!(net.to_map(&sys).validate().is_ok());
    }
}
