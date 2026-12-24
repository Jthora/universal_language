//! Where two structures agree, answered in levels: `semantically_equal` for GIR documents,
//! combinatorial maps and engine nets.
//!
//! `semantically_equal` is the comparison this repository has long named (FAILURES.md F-006,
//! FOR-AI.md section 4). Here it answers with the levels at which two structures agree, never
//! one true or false. Each level is a computation this crate already runs, so agreement is
//! stated at the computations that exist, and a case the code cannot settle comes back as the
//! next construction to add, with what it needs.
//!
//! Construction strings and their keys are compared grain by grain by `ul_equal.py`, beside the
//! keyer `ul_keys.py`. A converter between GIR and construction strings would let the two
//! comparisons read one structure.
//!
//! GIR levels:
//!
//! | Level | What agrees |
//! |---|---|
//! | `written` | the serialised document |
//! | `validation` | the validator's outcome: valid, and how many errors and warnings |
//! | `root sort` | the sort of the root node |
//! | `operations read` | the operation names [`detect_operations`] reads, as a multiset |
//! | `map counts` | the components and degree sequence of [`CombinatorialMap::from_gir`], the counts that do not depend on its rotation |
//! | `drawing` | the layout: every shape at its place and every connection, ids set aside |
//! | `after <operation>` | every reading above, after the same composer operation is applied to both |
//!
//! Map levels: `map` (the same map up to renumbering darts), `map up to mirror` (reversing every
//! rotation allowed as well) and `counts` (components, faces, genus, and the degrees other than 2).
//!
//! Net levels: `written` (the same agents and wiring), `net` (the same up to renumbering agents
//! and wires, every port and the interface's order kept) and `normal form` (the normal forms the
//! same in that sense). Interaction nets are strongly confluent (Lafont 1990), so a net reaches
//! at most one normal form, and two nets that reach the same one give the same result at their
//! interface.

use crate::composer::{abstract_op, detect_operations, embed, invert, negate};
use crate::engine::{Net, System};
use crate::error::UlResult;
use crate::map::CombinatorialMap;
use crate::renderer::compute_layout;
use crate::types::gir::Gir;
use crate::types::sort::Sort;
use crate::validator::validate;
use serde::Serialize;

/// One level of a comparison: whether the two agree there, and what each reads.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct Level {
    pub level: String,
    pub same: bool,
    pub a: String,
    pub b: String,
}

/// A case the code cannot settle yet: the next construction to add, and what it needs.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct NextConstruction {
    pub construction: String,
    pub needs: String,
}

/// The levels at which two structures agree, and what the code cannot settle yet.
#[derive(Debug, Clone, Default, PartialEq, Eq, Serialize)]
pub struct Agreement {
    pub levels: Vec<Level>,
    pub next: Vec<NextConstruction>,
}

impl Agreement {
    /// The levels at which the two agree, in the order they were read.
    pub fn agree_at(&self) -> Vec<&str> {
        self.levels
            .iter()
            .filter(|l| l.same)
            .map(|l| l.level.as_str())
            .collect()
    }

    /// The levels at which the two differ.
    pub fn differ_at(&self) -> Vec<&str> {
        self.levels
            .iter()
            .filter(|l| !l.same)
            .map(|l| l.level.as_str())
            .collect()
    }

    /// Whether the two agree at `level`; `None` when the level was not read.
    pub fn same_at(&self, level: &str) -> Option<bool> {
        self.levels.iter().find(|l| l.level == level).map(|l| l.same)
    }

    fn read(&mut self, level: impl Into<String>, a: String, b: String) {
        let same = a == b;
        self.read_with(level, same, a, b);
    }

    fn read_with(&mut self, level: impl Into<String>, same: bool, a: String, b: String) {
        self.levels.push(Level {
            level: level.into(),
            same,
            a,
            b,
        });
    }

    fn add_next(&mut self, construction: impl Into<String>, needs: impl Into<String>) {
        self.next.push(NextConstruction {
            construction: construction.into(),
            needs: needs.into(),
        });
    }
}

/// FNV-1a, 64 bits: a short, dependency-free digest for long readings.
fn digest(text: &str) -> u64 {
    let mut h: u64 = 0xcbf2_9ce4_8422_2325;
    for byte in text.bytes() {
        h ^= u64::from(byte);
        h = h.wrapping_mul(0x0100_0000_01b3);
    }
    h
}

fn round_numbers(v: &mut serde_json::Value) {
    match v {
        serde_json::Value::Number(n) => {
            if let Some(x) = n.as_f64() {
                let r = (x * 1000.0).round() / 1000.0;
                if let Some(m) = serde_json::Number::from_f64(r) {
                    *n = m;
                }
            }
        }
        serde_json::Value::Array(xs) => xs.iter_mut().for_each(round_numbers),
        serde_json::Value::Object(m) => m.values_mut().for_each(round_numbers),
        _ => {}
    }
}

/// The drawing the layout gives: every shape at its place and every connection, read to a
/// thousandth of a unit, ids set aside, in sorted order.
fn drawing(g: &Gir) -> String {
    let p = compute_layout(g, 400.0, 400.0);
    let mut lines: Vec<String> = p
        .elements
        .iter()
        .map(|e| {
            let mut shape = serde_json::to_value(&e.shape).unwrap_or_default();
            round_numbers(&mut shape);
            format!(
                "{shape} at {:.3},{:.3} {}",
                e.x,
                e.y,
                e.css_class.as_deref().unwrap_or("")
            )
        })
        .collect();
    lines.extend(p.connections.iter().map(|c| {
        format!(
            "wire {:.3},{:.3} {:.3},{:.3} directed {} dashed {}",
            c.x1, c.y1, c.x2, c.y2, c.directed, c.dashed
        )
    }));
    lines.sort();
    format!(
        "{} shapes, {} connections, digest {:016x}",
        p.elements.len(),
        p.connections.len(),
        digest(&lines.join("\n"))
    )
}

/// What each GIR computation in this crate returns for a document, ids set aside.
fn readings(g: &Gir) -> Vec<(&'static str, String)> {
    let v = validate(g, false);
    let root_sort = g
        .node(&g.root)
        .map(|n| n.sort.to_string())
        .unwrap_or_else(|| "no root node".to_string());
    let mut ops: Vec<&str> = detect_operations(g).iter().map(|o| o.operation).collect();
    ops.sort_unstable();
    let m = CombinatorialMap::from_gir(g);
    let drawn = if v.valid {
        drawing(g)
    } else {
        "not drawn: the document does not validate".to_string()
    };
    vec![
        (
            "validation",
            format!(
                "valid {}, {} errors, {} warnings",
                v.valid,
                v.errors.len(),
                v.warnings.len()
            ),
        ),
        ("root sort", root_sort),
        ("operations read", ops.join(", ")),
        (
            "map counts",
            format!(
                "{} components, degrees {:?}",
                m.components(),
                m.degree_sequence()
            ),
        ),
        ("drawing", drawn),
    ]
}

type Unary = fn(&Gir) -> UlResult<Gir>;

/// The composer's one-operand operations, with the sort each takes.
const UNARY: [(&str, Sort, Unary); 4] = [
    ("negate", Sort::Assertion, negate),
    ("embed", Sort::Assertion, embed),
    ("invert", Sort::Relation, invert),
    ("abstract", Sort::Entity, abstract_op),
];

fn root_sort(g: &Gir) -> Option<Sort> {
    g.node(&g.root).map(|n| n.sort)
}

fn joined(r: &[(&'static str, String)]) -> String {
    r.iter()
        .map(|(k, v)| format!("{k}: {v}"))
        .collect::<Vec<_>>()
        .join(" | ")
}

/// The levels at which two GIR documents agree: the repository's `semantically_equal`.
pub fn semantically_equal(a: &Gir, b: &Gir) -> Agreement {
    gir_agreement(a, b)
}

/// The levels at which two GIR documents agree, at the computations this crate runs on them
/// and after each composer operation that takes their root's sort.
pub fn gir_agreement(a: &Gir, b: &Gir) -> Agreement {
    let mut out = Agreement::default();
    let (wa, wb) = (
        serde_json::to_string(a).unwrap_or_default(),
        serde_json::to_string(b).unwrap_or_default(),
    );
    out.read_with(
        "written",
        wa == wb,
        format!("{} nodes, {} edges, digest {:016x}", a.nodes.len(), a.edges.len(), digest(&wa)),
        format!("{} nodes, {} edges, digest {:016x}", b.nodes.len(), b.edges.len(), digest(&wb)),
    );
    let (ra, rb) = (readings(a), readings(b));
    for ((name, x), (_, y)) in ra.iter().zip(rb.iter()) {
        out.read(*name, x.clone(), y.clone());
    }
    let (sa, sb) = (root_sort(a), root_sort(b));
    for (name, sort, op) in UNARY {
        if sa != Some(sort) || sb != Some(sort) {
            continue;
        }
        let level = format!("after {name}");
        match (op(a), op(b)) {
            (Ok(x), Ok(y)) => {
                let (rx, ry) = (readings(&x), readings(&y));
                out.read_with(level, rx == ry, joined(&rx), joined(&ry));
            }
            (x, y) => {
                let say = |r: &UlResult<Gir>| match r {
                    Ok(_) => "applied".to_string(),
                    Err(e) => format!("error: {e}"),
                };
                out.read(level, say(&x), say(&y));
            }
        }
    }
    if wa != wb {
        out.add_next(
            "GIR compared up to node ids and the order its nodes and edges are listed in",
            "a canonical form of the typed graph. For a graph that carries its rotation the map \
             code gives one (CombinatorialMap::canonical_code_labelled); GIR carries no rotation \
             (map.rs module note) and its cross-edges may close cycles. A rotation at each vertex, \
             cross-links written as labels on an acyclic term graph \
             (research/engineering/ir-decision.md), or a converter to construction strings would \
             settle it",
        );
    }
    let has_modifier = |g: &Gir| g.nodes.iter().any(|n| n.sort == Sort::Modifier);
    if has_modifier(a) || has_modifier(b) {
        out.add_next(
            "a modifier's sort that says what it applies to",
            "Sort::Modifier gives one sort to the angle modify_entity and modify_relation read, \
             the quantifier quantify reads, the mark modify_assertion reads and the result of \
             abstract, so the validator and this comparison cannot tell them apart; a \
             discriminant computed from the modifier's own construction would",
        );
    }
    out
}

/// The levels at which two combinatorial maps agree.
pub fn map_agreement(a: &CombinatorialMap, b: &CombinatorialMap) -> Agreement {
    let mut out = Agreement::default();
    let say = |m: &CombinatorialMap| {
        format!(
            "{} edges, {} components",
            m.edge_count(),
            m.components()
        )
    };
    out.read_with("map", a.same_map(b), say(a), say(b));
    out.read_with("map up to mirror", a.same_map_up_to_mirror(b), say(a), say(b));
    out.read(
        "counts",
        format!("{:?}", a.essential_invariants()),
        format!("{:?}", b.essential_invariants()),
    );
    out
}

/// The levels at which two nets of one system agree, normal forms included when both reach
/// one within `budget` interactions.
pub fn net_agreement(sys: &System, a: &Net, b: &Net, budget: usize) -> Agreement {
    let mut out = Agreement::default();
    // A closed wire with no agent holds no port, so the map leaves it out; the count goes beside
    // the map's code, and two nets that differ only in closed wires read apart.
    let code = |n: &Net| {
        let (m, labels) = n.to_labelled_map(sys);
        (m.canonical_code_labelled(&labels), n.closed_wires())
    };
    let say = |n: &Net| match n.closed_wires() {
        0 => format!("{} agents", n.live_agents()),
        c => format!("{} agents and {c} closed wires", n.live_agents()),
    };
    out.read_with("written", a == b, say(a), say(b));
    out.read_with("net", code(a) == code(b), say(a), say(b));
    let (mut na, mut nb) = (a.clone(), b.clone());
    match (na.normalize_within(sys, budget), nb.normalize_within(sys, budget)) {
        (Some(xa), Some(xb)) => {
            let tell = |n: &Net, steps: usize| {
                format!("{} agents after {steps} interactions", n.live_agents())
            };
            out.read_with("normal form", code(&na) == code(&nb), tell(&na, xa), tell(&nb, xb));
        }
        (xa, xb) => {
            let which = match (xa, xb) {
                (None, None) => "either net",
                (None, _) => "the first net",
                _ => "the second net",
            };
            out.add_next(
                "the normal form of a net that has not reached one",
                format!(
                    "{budget} interactions ran out for {which}; a larger budget, or a termination \
                     argument for the rule set, since an interaction system need not terminate"
                ),
            );
        }
    }
    out
}
