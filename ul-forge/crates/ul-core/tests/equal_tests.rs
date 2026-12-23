//! `equal.rs`: the levels at which two GIR documents, maps or nets agree, and the canonical
//! code of a combinatorial map.

use ul_core::composer::{conjoin, invert, modify_entity, negate, predicate};
use ul_core::engine::{Net, Port, RPort, Rule, SymbolId, System};
use ul_core::equal::{gir_agreement, map_agreement, net_agreement, semantically_equal};
use ul_core::map::CombinatorialMap;
use ul_core::types::gir::Gir;
use ul_core::types::node::{EnclosureShape, Node};

// ── GIR ──────────────────────────────────────────────────────────────────────

fn point(id: &str) -> Gir {
    Gir::new(id, vec![Node::point(id)], vec![])
}

fn line(id: &str) -> Gir {
    let mut n = Node::line(id, true);
    n.direction = Some([1.0, 0.0]);
    Gir::new(id, vec![n], vec![])
}

fn curve(id: &str) -> Gir {
    Gir::new(id, vec![Node::curve(id, 0.5)], vec![])
}

fn circle(id: &str) -> Gir {
    Gir::new(id, vec![Node::enclosure(id, EnclosureShape::Circle)], vec![])
}

fn angle(id: &str) -> Gir {
    Gir::new(id, vec![Node::angle(id, 60.0)], vec![])
}

#[test]
fn a_document_agrees_with_itself_at_every_level() {
    let a = predicate(&point("s"), &line("r"), &point("o")).unwrap();
    let r = semantically_equal(&a, &a);
    assert!(r.differ_at().is_empty(), "{:?}", r.differ_at());
    assert!(r.agree_at().contains(&"after negate"));
    assert!(r.next.is_empty());
}

#[test]
fn other_node_ids_differ_only_as_written() {
    let a = predicate(&point("s"), &line("r"), &point("o")).unwrap();
    let b = predicate(&point("x"), &line("y"), &point("z")).unwrap();
    let r = gir_agreement(&a, &b);
    assert_eq!(r.differ_at(), vec!["written"]);
    assert!(r
        .next
        .iter()
        .any(|n| n.construction.contains("node ids")));
}

#[test]
fn inverting_a_relation_twice_writes_the_relation_again() {
    let r = line("r");
    let twice = invert(&invert(&r).unwrap()).unwrap();
    assert_eq!(gir_agreement(&r, &twice).same_at("written"), Some(true));
    let once = invert(&r).unwrap();
    assert_eq!(gir_agreement(&r, &once).same_at("written"), Some(false));
}

#[test]
fn negating_twice_builds_another_construction() {
    // Two more enclosing frames: two more closed runs, and the computations that exist read
    // them. The repository's logic is intuitionistic, so no rule removes the double frame.
    let a = predicate(&point("s"), &line("r"), &point("o")).unwrap();
    let nn = negate(&negate(&a).unwrap()).unwrap();
    let r = gir_agreement(&a, &nn);
    assert_eq!(r.same_at("root sort"), Some(true));
    assert_eq!(r.same_at("written"), Some(false));
    assert_eq!(r.same_at("operations read"), Some(false));
    assert_eq!(r.same_at("map counts"), Some(false));
}

#[test]
fn conjoining_in_either_order_reads_alike_at_the_counting_computations() {
    let p = predicate(&point("s"), &line("r"), &point("o")).unwrap();
    let q = predicate(&point("s"), &curve("r"), &circle("o")).unwrap();
    let pq = conjoin(&p, &q).unwrap();
    let qp = conjoin(&q, &p).unwrap();
    let r = gir_agreement(&pq, &qp);
    assert_eq!(r.same_at("written"), Some(false));
    for level in ["validation", "root sort", "operations read", "map counts"] {
        assert_eq!(r.same_at(level), Some(true), "{level}");
    }
}

#[test]
fn a_modifier_brings_its_sort_as_the_next_construction() {
    let m = modify_entity(&angle("m"), &point("e")).unwrap();
    let r = gir_agreement(&m, &m);
    assert!(r.next.iter().any(|n| n.construction.contains("modifier")));
}

#[test]
fn documents_of_other_sorts_part_at_the_root_sort() {
    let r = gir_agreement(&point("p"), &line("p"));
    assert_eq!(r.same_at("root sort"), Some(false));
}

// ── maps ─────────────────────────────────────────────────────────────────────

fn chiral() -> CombinatorialMap {
    // map.rs `a_loop_beside_two_edges_is_chiral`: a path A-B-C, a loop at C, a pendant C-D
    CombinatorialMap::from_rotations(
        vec![
            ("A".into(), vec![0]),
            ("B".into(), vec![1, 2]),
            ("C".into(), vec![3, 4, 5, 6]),
            ("D".into(), vec![7]),
        ],
        8,
    )
}

#[test]
fn a_relabelled_map_is_the_same_map() {
    let m = chiral();
    let relabelled = m.relabel(&[2, 0, 3, 1], &[true, false, true, true]);
    assert_ne!(relabelled, m, "the renumbering changes the darts");
    assert!(m.same_map(&relabelled));
    assert_eq!(m.canonical_code(), relabelled.canonical_code());
}

#[test]
fn a_chiral_map_and_its_mirror_agree_only_up_to_mirroring() {
    let m = chiral();
    let r = map_agreement(&m, &m.mirror());
    assert_eq!(r.same_at("map"), Some(false));
    assert_eq!(r.same_at("map up to mirror"), Some(true));
    assert_eq!(r.same_at("counts"), Some(true));
}

#[test]
fn an_achiral_map_is_its_own_mirror() {
    let t = CombinatorialMap::cycle(3);
    assert!(t.same_map(&t.mirror()));
}

#[test]
fn a_triangle_and_a_square_share_their_counts_and_not_their_map() {
    let r = map_agreement(&CombinatorialMap::cycle(3), &CombinatorialMap::cycle(4));
    assert_eq!(r.same_at("counts"), Some(true));
    assert_eq!(r.same_at("map"), Some(false));
}

#[test]
fn a_subdivided_triangle_is_the_square_map() {
    let t = CombinatorialMap::cycle(3).subdivide(0);
    assert!(t.same_map(&CombinatorialMap::cycle(4)));
}

#[test]
fn a_cycle_and_a_path_are_other_maps() {
    let r = map_agreement(&CombinatorialMap::cycle(4), &CombinatorialMap::path(4));
    assert!(r.agree_at().is_empty(), "{:?}", r.agree_at());
}

#[test]
fn the_order_components_are_joined_in_does_not_reach_the_code() {
    let (c, p) = (CombinatorialMap::cycle(3), CombinatorialMap::path(2));
    assert!(c.disjoint_union(&p).same_map(&p.disjoint_union(&c)));
}

#[test]
fn beside_in_either_order_is_one_map() {
    // map.rs `placement_handedness_is_invisible_to_the_map`, decided by the code
    let a_then_b = CombinatorialMap::from_rotations(
        vec![
            ("a_c".into(), vec![0, 2]),
            ("a_1".into(), vec![1]),
            ("a_2".into(), vec![3]),
            ("b_1".into(), vec![4]),
            ("b_2".into(), vec![5]),
        ],
        6,
    );
    let b_then_a = CombinatorialMap::from_rotations(
        vec![
            ("b_1".into(), vec![0]),
            ("b_2".into(), vec![1]),
            ("a_c".into(), vec![2, 4]),
            ("a_1".into(), vec![3]),
            ("a_2".into(), vec![5]),
        ],
        6,
    );
    assert!(a_then_b.same_map(&b_then_a));
}

#[test]
fn labels_on_darts_part_maps_the_bare_code_joins() {
    let m = CombinatorialMap::path(1);
    let ab = vec!["a".to_string(), "b".to_string()];
    let aa = vec!["a".to_string(), "a".to_string()];
    let ba = vec!["b".to_string(), "a".to_string()];
    assert_eq!(m.canonical_code_labelled(&ab), m.canonical_code_labelled(&ba));
    assert_ne!(m.canonical_code_labelled(&ab), m.canonical_code_labelled(&aa));
}

// ── nets ─────────────────────────────────────────────────────────────────────

/// Unary addition (Gay 1991 section 1, as engine.rs's tests build it): Z, S and Add.
fn arithmetic() -> (System, SymbolId, SymbolId, SymbolId) {
    let mut sys = System::new();
    let z = sys.symbol("Z", 0);
    let s = sys.symbol("S", 1);
    let add = sys.symbol("Add", 2);
    sys.rule(
        add,
        z,
        Rule {
            rhs_agents: vec![],
            links: vec![(RPort::Iface(0), RPort::Iface(1))],
        },
    )
    .unwrap();
    sys.rule(
        add,
        s,
        Rule {
            rhs_agents: vec![s, add],
            links: vec![
                (RPort::New(0, 0), RPort::Iface(1)),
                (RPort::New(0, 1), RPort::New(1, 2)),
                (RPort::New(1, 0), RPort::Iface(2)),
                (RPort::New(1, 1), RPort::Iface(0)),
            ],
        },
    )
    .unwrap();
    (sys, z, s, add)
}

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

fn sum(sys: &(System, SymbolId, SymbolId, SymbolId), x: usize, y: usize) -> Net {
    let (_, z, s, add) = *sys;
    let mut net = Net::new();
    let a = num(&mut net, z, s, x);
    let b = num(&mut net, z, s, y);
    let adder = net.add(add);
    let result = net.free_port();
    net.wire((adder, 0), a);
    net.wire((adder, 1), b);
    net.wire((adder, 2), (result, 0));
    net
}

#[test]
fn two_plus_one_and_one_plus_two_reach_one_normal_form() {
    let sys = arithmetic();
    let r = net_agreement(&sys.0, &sum(&sys, 2, 1), &sum(&sys, 1, 2), 1000);
    assert_eq!(r.same_at("written"), Some(false));
    assert_eq!(r.same_at("net"), Some(false));
    assert_eq!(r.same_at("normal form"), Some(true));
}

#[test]
fn other_sums_reach_other_normal_forms() {
    let sys = arithmetic();
    let r = net_agreement(&sys.0, &sum(&sys, 2, 2), &sum(&sys, 1, 2), 1000);
    assert_eq!(r.same_at("normal form"), Some(false));
}

#[test]
fn a_net_built_in_another_order_is_the_same_net() {
    let sys = arithmetic();
    let (_, z, s, add) = sys;
    let a = sum(&sys, 1, 1);
    let mut b = Net::new();
    let result = b.free_port();
    let adder = b.add(add);
    let y = num(&mut b, z, s, 1);
    let x = num(&mut b, z, s, 1);
    b.wire((adder, 2), (result, 0));
    b.wire((adder, 1), y);
    b.wire((adder, 0), x);
    let r = net_agreement(&sys.0, &a, &b, 1000);
    assert_eq!(r.same_at("written"), Some(false));
    assert_eq!(r.same_at("net"), Some(true));
    assert_eq!(r.same_at("normal form"), Some(true));
}

#[test]
fn which_port_is_principal_is_kept() {
    // a numeral one, with the adder's two numeral ports swapped: the same graph, and the same
    // cyclic rotation at the adder up to a turn, but another net
    let sys = arithmetic();
    let (_, z, s, add) = sys;
    let build = |swap: bool| {
        let mut net = Net::new();
        let a = num(&mut net, z, s, 1);
        let b = num(&mut net, z, s, 0);
        let adder = net.add(add);
        let result = net.free_port();
        let (p, q) = if swap { (1, 2) } else { (0, 1) };
        net.wire((adder, p), a);
        net.wire((adder, q), b);
        net.wire((adder, if swap { 0 } else { 2 }), (result, 0));
        net
    };
    let r = net_agreement(&sys.0, &build(false), &build(true), 1000);
    assert_eq!(r.same_at("net"), Some(false));
}

#[test]
fn a_net_that_does_not_reach_normal_form_is_the_next_construction() {
    let mut sys = System::new();
    let a = sys.symbol("A", 0);
    let b = sys.symbol("B", 0);
    sys.rule(
        a,
        b,
        Rule {
            rhs_agents: vec![a, b],
            links: vec![(RPort::New(0, 0), RPort::New(1, 0))],
        },
    )
    .unwrap();
    let mut net = Net::new();
    let x = net.add(a);
    let y = net.add(b);
    net.wire((x, 0), (y, 0));
    let r = net_agreement(&sys, &net, &net, 50);
    assert_eq!(r.same_at("normal form"), None);
    assert!(r.next.iter().any(|n| n.construction.contains("normal form")));
    assert_eq!(r.same_at("net"), Some(true));
}

#[test]
fn bounded_normalisation_counts_the_interactions() {
    let sys = arithmetic();
    let mut net = sum(&sys, 2, 2);
    assert_eq!(net.normalize_within(&sys.0, 2), None);
    let mut net2 = sum(&sys, 2, 2);
    assert_eq!(net2.normalize_within(&sys.0, 1000), Some(3));
    net.normalize_within(&sys.0, 1000);
    assert_eq!(net.live_agents(), net2.live_agents());
}
