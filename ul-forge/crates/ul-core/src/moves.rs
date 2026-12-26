//! UQPL's first instruction set, run on the engine: the moves of three axes onto the
//! octahedron's six directions (`spec/uqpl-moves.md`).
//!
//! A move sends each of the axes X, Y, Z to one of the six directions +X, -X, +Y, -Y, +Z, -Z,
//! and is written by its three images, `map(+Y,-X,+Z)`. There are 6 x 6 x 6 of them, and one done
//! after another is again one of them.
//!
//! On the engine a move runs in the **places reading**. A state is a `Row` agent whose three
//! auxiliary ports hold the directions standing in the places X, Y and Z (each an agent with no
//! auxiliary port). The move m takes the row s to s after m: place a of the new row holds what
//! stood in place b of the old one when m sends a to +b, and its opposite when m sends a to -b.
//!
//! An instruction is an agent with one auxiliary port. When its principal meets a row's, its rule
//! builds the next row and hands it on along the auxiliary wire. The engine registers a rule only
//! when it uses every wire exactly once (`System::rule`), so:
//!
//! - a place read once is a rewiring, through a `Neg` agent where the sign is minus;
//! - a place read by two or three places goes through `Dup` agents, one copy each;
//! - a place nothing reads is wired to an `Erase` agent.
//!
//! The merge `map(+X,+X,+Z)` therefore registers only with one `Dup` and one `Erase` written into
//! its rule, and the bare rewiring that reads place X twice and leaves place Y unread is refused.
//! For every move the rule holds as many `Erase` agents as the move's erase count (3 minus its
//! rank, the number of axes whose difference it loses), and as many `Dup` agents.

use crate::engine::{Net, RPort, Rule, System, SymbolId};
use std::collections::{HashMap, VecDeque};

pub const AXES: [char; 3] = ['X', 'Y', 'Z'];

/// A direction: (axis 0, 1 or 2; sign +1 or -1).
pub type Dir = (usize, i8);
/// A move: the images of X, Y and Z.
pub type Move = [Dir; 3];

/// The axes in place.
pub const IDENTITY: Move = [(0, 1), (1, 1), (2, 1)];

/// The six directions, in the order +X, -X, +Y, -Y, +Z, -Z.
pub const DIRS: [Dir; 6] = [(0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)];

pub fn dir_str(d: Dir) -> String {
    format!("{}{}", if d.1 > 0 { '+' } else { '-' }, AXES[d.0])
}

pub fn parse_dir(s: &str) -> Result<Dir, String> {
    let t = s.trim();
    let mut ch = t.chars();
    let sign = match ch.next() {
        Some('+') => 1,
        Some('-') => -1,
        _ => return Err(format!("not a direction: {s:?}")),
    };
    let axis = match ch.next().map(|c| c.to_ascii_uppercase()) {
        Some('X') => 0,
        Some('Y') => 1,
        Some('Z') => 2,
        _ => return Err(format!("not a direction: {s:?}")),
    };
    if ch.next().is_some() {
        return Err(format!("not a direction: {s:?}"));
    }
    Ok((axis, sign))
}

/// A move's construction string.
pub fn move_str(m: &Move) -> String {
    format!("map({},{},{})", dir_str(m[0]), dir_str(m[1]), dir_str(m[2]))
}

pub fn parse_move(s: &str) -> Result<Move, String> {
    let t = s.trim();
    let inner = t
        .strip_prefix("map(")
        .and_then(|r| r.strip_suffix(')'))
        .ok_or_else(|| format!("not a move: {s:?}"))?;
    let parts: Vec<&str> = inner.split(',').collect();
    if parts.len() != 3 {
        return Err(format!("a move names three images: {s:?}"));
    }
    Ok([parse_dir(parts[0])?, parse_dir(parts[1])?, parse_dir(parts[2])?])
}

/// Every move, the image of X varying slowest.
pub fn all_moves() -> Vec<Move> {
    let mut out = Vec::with_capacity(216);
    for a in DIRS {
        for b in DIRS {
            for c in DIRS {
                out.push([a, b, c]);
            }
        }
    }
    out
}

/// The move m on the direction d.
pub fn act(m: &Move, d: Dir) -> Dir {
    let (b, t) = m[d.0];
    (b, d.1 * t)
}

/// a after b: first b, then a.
pub fn compose(a: &Move, b: &Move) -> Move {
    [act(a, b[0]), act(a, b[1]), act(a, b[2])]
}

/// How many distinct axes the move's images use.
pub fn rank(m: &Move) -> usize {
    let mut seen = [false; 3];
    for d in m {
        seen[d.0] = true;
    }
    seen.iter().filter(|&&x| x).count()
}

/// How many axes' difference the move loses.
pub fn erase_count(m: &Move) -> usize {
    3 - rank(m)
}

/// The instruction set of `spec/uqpl-moves.md` with the quarter turn's sense as its setting:
/// exchange Y with Z, a quarter turn about Z (sense `true` takes X to Y, `false` takes X to -Y),
/// merge Y into X.
pub fn instruction_set(turn_x_to_y: bool) -> [Move; 3] {
    let exchange = [(0, 1), (2, 1), (1, 1)];
    let turn = if turn_x_to_y {
        [(1, 1), (0, -1), (2, 1)]
    } else {
        [(1, -1), (0, 1), (2, 1)]
    };
    let merge = [(0, 1), (0, 1), (2, 1)];
    [exchange, turn, merge]
}

/// Shortest chains from the axes in place, each step one generator applied after (the
/// directions reading): every move reached with its shortest length.
pub fn shortest_lengths(gens: &[Move]) -> HashMap<Move, usize> {
    let mut dist = HashMap::new();
    dist.insert(IDENTITY, 0usize);
    let mut q = VecDeque::from([IDENTITY]);
    while let Some(x) = q.pop_front() {
        let dx = dist[&x];
        for g in gens {
            let y = compose(g, &x);
            if !dist.contains_key(&y) {
                dist.insert(y, dx + 1);
                q.push_back(y);
            }
        }
    }
    dist
}

fn dir_index(d: Dir) -> usize {
    d.0 * 2 + if d.1 > 0 { 0 } else { 1 }
}

/// What one run on the engine did.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct RunReport {
    /// The row at the end, read off the net.
    pub result: Move,
    /// Every interaction the reduction fired.
    pub interactions: usize,
    /// Instruction meeting a row.
    pub steps: usize,
    pub negs: usize,
    pub dups: usize,
    pub erases: usize,
    /// Copies and erases the chain's rules wrote, summed over its instructions.
    pub dups_written: usize,
    pub erases_written: usize,
    /// No active pair left at the end.
    pub normal: bool,
}

/// The engine's system for the moves: direction agents, the row, `Neg`, `Dup`, `Erase`, and one
/// instruction agent per registered move.
pub struct Moves {
    pub sys: System,
    dir_sym: [SymbolId; 6],
    row: SymbolId,
    neg: SymbolId,
    dup: SymbolId,
    erase: SymbolId,
    instr: Vec<(Move, SymbolId, usize, usize)>,
}

impl Default for Moves {
    fn default() -> Self {
        Self::new()
    }
}

impl Moves {
    pub fn new() -> Self {
        let mut sys = System::new();
        let dir_sym = DIRS.map(|d| sys.symbol(&dir_str(d), 0));
        let row = sys.symbol("Row", 3);
        let neg = sys.symbol("Neg", 1);
        let dup = sys.symbol("Dup", 2);
        let erase = sys.symbol("Erase", 0);
        for d in DIRS {
            let s = dir_sym[dir_index(d)];
            let o = dir_sym[dir_index((d.0, -d.1))];
            // Neg meets a direction: its opposite, on Neg's auxiliary wire
            sys.rule(
                neg,
                s,
                Rule { rhs_agents: vec![o], links: vec![(RPort::Iface(0), RPort::New(0, 0))] },
            )
            .expect("Neg's rule is linear");
            // Dup meets a direction: two of it, one on each auxiliary wire
            sys.rule(
                dup,
                s,
                Rule {
                    rhs_agents: vec![s, s],
                    links: vec![(RPort::Iface(0), RPort::New(0, 0)), (RPort::Iface(1), RPort::New(1, 0))],
                },
            )
            .expect("Dup's rule is linear");
            // Erase meets a direction: nothing is left
            sys.rule(erase, s, Rule { rhs_agents: vec![], links: vec![] })
                .expect("Erase's rule is linear");
        }
        Moves { sys, dir_sym, row, neg, dup, erase, instr: Vec::new() }
    }

    /// The rule for the move m meeting a row, every copy and every erase written as an agent.
    /// Interface 0 is the instruction's auxiliary wire (where the new row goes); interface 1 + b
    /// is what stood in place b of the old row. Returns the rule with its copies and erases.
    pub fn rule_for(&self, m: &Move) -> (Rule, usize, usize) {
        let mut agents: Vec<SymbolId> = vec![self.row];
        let mut links: Vec<(RPort, RPort)> = vec![(RPort::New(0, 0), RPort::Iface(0))];
        let (mut copies, mut erases) = (0, 0);
        for b in 0..3 {
            let readers: Vec<usize> = (0..3).filter(|&a| m[a].0 == b).collect();
            if readers.is_empty() {
                agents.push(self.erase);
                links.push((RPort::Iface(1 + b), RPort::New(agents.len() - 1, 0)));
                erases += 1;
                continue;
            }
            let mut outs: Vec<RPort> = vec![RPort::Iface(1 + b)];
            while outs.len() < readers.len() {
                let src = outs.pop().expect("one wire at least");
                agents.push(self.dup);
                let k = agents.len() - 1;
                links.push((src, RPort::New(k, 0)));
                outs.push(RPort::New(k, 1));
                outs.push(RPort::New(k, 2));
                copies += 1;
            }
            for (&a, src) in readers.iter().zip(outs) {
                self.place(&mut agents, &mut links, src, a, m[a].1);
            }
        }
        (Rule { rhs_agents: agents, links }, copies, erases)
    }

    /// The rule a move would have as a bare rewiring: each new place wired straight to the old
    /// place it reads (a minus sign through `Neg`), with no `Dup` and no `Erase`.
    pub fn bare_rule_for(&self, m: &Move) -> Rule {
        let mut agents: Vec<SymbolId> = vec![self.row];
        let mut links: Vec<(RPort, RPort)> = vec![(RPort::New(0, 0), RPort::Iface(0))];
        for a in 0..3 {
            self.place(&mut agents, &mut links, RPort::Iface(1 + m[a].0), a, m[a].1);
        }
        Rule { rhs_agents: agents, links }
    }

    fn place(&self, agents: &mut Vec<SymbolId>, links: &mut Vec<(RPort, RPort)>, src: RPort, a: usize, sign: i8) {
        if sign > 0 {
            links.push((src, RPort::New(0, 1 + a)));
        } else {
            agents.push(self.neg);
            let k = agents.len() - 1;
            links.push((src, RPort::New(k, 0)));
            links.push((RPort::New(k, 1), RPort::New(0, 1 + a)));
        }
    }

    /// Register a move as an instruction; the engine refuses the rule if it drops a wire or uses
    /// one twice. Returns the instruction's index in this system.
    pub fn add(&mut self, m: Move) -> Result<usize, String> {
        let (rule, copies, erases) = self.rule_for(&m);
        let s = self.sys.symbol(&move_str(&m), 1);
        self.sys.rule(s, self.row, rule)?;
        self.instr.push((m, s, copies, erases));
        Ok(self.instr.len() - 1)
    }

    /// Offer the engine a move's bare rewiring as a rule; the engine's answer is returned.
    pub fn try_bare(&mut self, m: Move) -> Result<(), String> {
        let rule = self.bare_rule_for(&m);
        let s = self.sys.symbol(&format!("bare {}", move_str(&m)), 1);
        self.sys.rule(s, self.row, rule)
    }

    /// The copies and erases the rule of instruction k writes.
    pub fn written(&self, k: usize) -> (usize, usize) {
        (self.instr[k].2, self.instr[k].3)
    }

    /// Run a chain of registered instructions (by index) on a row, reducing the net to normal
    /// form and tallying each interaction by kind; the row at the end is read off the net.
    pub fn run(&self, start: &Move, chain: &[usize]) -> Result<RunReport, String> {
        let mut net = Net::new();
        let row = net.add(self.row);
        for (p, d) in start.iter().enumerate() {
            let a = net.add(self.dir_sym[dir_index(*d)]);
            net.wire((row, 1 + p), (a, 0));
        }
        let mut prev = (row, 0);
        let mut rep = RunReport {
            result: IDENTITY,
            interactions: 0,
            steps: 0,
            negs: 0,
            dups: 0,
            erases: 0,
            dups_written: 0,
            erases_written: 0,
            normal: false,
        };
        for &k in chain {
            let a = net.add(self.instr[k].1);
            net.wire(prev, (a, 0));
            prev = (a, 1);
            rep.dups_written += self.instr[k].2;
            rep.erases_written += self.instr[k].3;
        }
        let h = net.free_port();
        net.wire(prev, (h, 0));
        while let Some(&(a, b)) = net.active_pairs(&self.sys).first() {
            for s in [net.symbol_of(a), net.symbol_of(b)].into_iter().flatten() {
                if s == self.row {
                    rep.steps += 1;
                } else if s == self.neg {
                    rep.negs += 1;
                } else if s == self.dup {
                    rep.dups += 1;
                } else if s == self.erase {
                    rep.erases += 1;
                }
            }
            net.apply(&self.sys, a, b)?;
            rep.interactions += 1;
        }
        rep.normal = net.active_pairs(&self.sys).is_empty();
        rep.result = self.read_row(&net, h)?;
        Ok(rep)
    }

    /// Read the row standing at the handle off the net's export (`Net::to_map`): its principal
    /// dart is the one wired to the handle, and the three after it in the rotation are the places
    /// X, Y and Z.
    fn read_row(&self, net: &Net, handle: usize) -> Result<Move, String> {
        let map = net.to_map(&self.sys);
        let at_handle = format!("FREE#{handle}");
        for v in map.vertices() {
            if !map.origin(v[0]).starts_with("Row#") {
                continue;
            }
            let Some(i) = v.iter().position(|&d| map.origin(d ^ 1) == at_handle) else {
                continue;
            };
            if v.len() != 4 {
                return Err(format!("a row with {} wired ports", v.len()));
            }
            let mut out = IDENTITY;
            for (p, slot) in out.iter_mut().enumerate() {
                let other = map.origin(v[(i + 1 + p) % 4] ^ 1);
                let name = other.split('#').next().unwrap_or("");
                *slot = parse_dir(name)?;
            }
            return Ok(out);
        }
        Err("no row at the handle".into())
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashSet;

    #[test]
    fn the_216_moves_close_and_split_by_rank() {
        let moves = all_moves();
        assert_eq!(moves.len(), 216);
        let set: HashSet<Move> = moves.iter().copied().collect();
        assert_eq!(set.len(), 216);
        let mut by_rank = [0usize; 4];
        let (mut closed, mut upper, mut lower) = (0, 0, 0);
        for a in &moves {
            by_rank[rank(a)] += 1;
            for b in &moves {
                let c = compose(a, b);
                closed += set.contains(&c) as usize;
                upper += (rank(&c) <= rank(a).min(rank(b))) as usize;
                lower += (rank(&c) + 3 >= rank(a) + rank(b)) as usize;
            }
        }
        assert_eq!(by_rank, [0, 24, 144, 48]);
        assert_eq!((closed, upper, lower), (46656, 46656, 46656));
        for m in &moves {
            assert_eq!(parse_move(&move_str(m)).unwrap(), *m);
        }
    }

    #[test]
    fn three_instructions_make_every_move_in_eight_or_nine_by_the_turns_sense() {
        let d = shortest_lengths(&instruction_set(true));
        assert_eq!(d.len(), 216);
        assert_eq!(*d.values().max().unwrap(), 8);
        assert_eq!(d.values().filter(|&&v| v == 8).count(), 13);
        let d = shortest_lengths(&instruction_set(false));
        assert_eq!(d.len(), 216);
        assert_eq!(*d.values().max().unwrap(), 9);
        let mut nine: Vec<String> = d.iter().filter(|&(_, &v)| v == 9).map(|(m, _)| move_str(m)).collect();
        nine.sort();
        assert_eq!(nine, vec!["map(+X,-Z,+Z)", "map(+Y,+Z,+Z)"]);
    }

    #[test]
    fn the_bare_merge_is_refused_and_registers_with_its_copy_and_erase_written() {
        let [exchange, turn, merge] = instruction_set(true);
        let mut mv = Moves::new();
        assert!(mv.try_bare(exchange).is_ok());
        assert!(mv.try_bare(turn).is_ok());
        let err = mv.try_bare(merge).unwrap_err();
        assert!(err.contains("no free copy") || err.contains("no free delete"), "{err}");
        let k = mv.add(merge).unwrap();
        assert_eq!(mv.written(k), (1, 1));
    }

    #[test]
    fn every_move_registers_with_as_many_erases_as_its_erase_count() {
        let mut mv = Moves::new();
        let mut refused_bare = 0;
        for m in all_moves() {
            let k = mv.add(m).unwrap();
            assert_eq!(mv.written(k), (erase_count(&m), erase_count(&m)), "{}", move_str(&m));
            if mv.try_bare(m).is_err() {
                refused_bare += 1;
                assert!(rank(&m) < 3);
            }
        }
        assert_eq!(refused_bare, 168);
    }

    #[test]
    fn chains_on_the_engine_run_the_places_reading_and_fire_every_written_erase() {
        let set = instruction_set(true);
        let mut mv = Moves::new();
        let ks: Vec<usize> = set.iter().map(|&m| mv.add(m).unwrap()).collect();
        let mut runs = 0;
        // every chain of up to five instructions, from the axes in place
        for len in 0..=5usize {
            for code in 0..3usize.pow(len as u32) {
                let mut chain = Vec::with_capacity(len);
                let mut c = code;
                for _ in 0..len {
                    chain.push(ks[c % 3]);
                    c /= 3;
                }
                let rep = mv.run(&IDENTITY, &chain).unwrap();
                // the places reading: the row s becomes s after m, step by step
                let mut want = IDENTITY;
                for &k in &chain {
                    want = compose(&want, &set[k]);
                }
                assert_eq!(rep.result, want);
                assert!(rep.normal);
                assert_eq!(rep.steps, len);
                assert_eq!(rep.erases, rep.erases_written);
                assert_eq!(rep.dups, rep.dups_written);
                assert!(erase_count(&rep.result) <= rep.erases_written);
                runs += 1;
            }
        }
        assert_eq!(runs, 1 + 3 + 9 + 27 + 81 + 243);
    }

    #[test]
    fn one_instruction_from_every_state() {
        let set = instruction_set(true);
        let mut mv = Moves::new();
        let ks: Vec<usize> = set.iter().map(|&m| mv.add(m).unwrap()).collect();
        for s in all_moves() {
            for (j, &k) in ks.iter().enumerate() {
                let rep = mv.run(&s, &[k]).unwrap();
                assert_eq!(rep.result, compose(&s, &set[j]));
                assert_eq!(rep.erases, erase_count(&set[j]));
            }
        }
    }
}
