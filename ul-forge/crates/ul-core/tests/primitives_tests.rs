//! The primitives table against the definitions it carries.
//!
//! `src/primitives.rs` holds the six primitives by their definitions, with their keys. A table
//! written by hand goes stale unless something compares it to its source, so these tests compare
//! it field for field with `tests/fixtures/primitives.json`, which `tools/ul_primitive_seat.py
//! fixture` in the ul_agent repository writes from ONTOLOGY.md and the keyer. They also hold the
//! placement channel's marks and the GIR's node types to the same six.

use std::path::PathBuf;

use serde_json::Value;
use ul_core::placement::Mark;
use ul_core::primitives::{by_name, PRIMITIVES};
use ul_core::NodeType;

fn fixture() -> Value {
    let path = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("tests/fixtures/primitives.json");
    let text = std::fs::read_to_string(&path).unwrap_or_else(|e| {
        panic!(
            "{} could not be read ({e}). Write it with `python3 tools/ul_primitive_seat.py fixture --out PATH` \
             from the ul_agent repository.",
            path.display()
        )
    });
    serde_json::from_str(&text).expect("tests/fixtures/primitives.json holds one JSON document")
}

#[test]
fn the_table_carries_the_fixture_field_for_field() {
    let f = fixture();
    let rows = f["primitives"].as_array().expect("the fixture lists `primitives`");
    assert_eq!(
        rows.len(),
        PRIMITIVES.len(),
        "the fixture and the table list different numbers of primitives"
    );
    for (row, p) in rows.iter().zip(PRIMITIVES.iter()) {
        for (field, value) in [
            ("primitive", p.name),
            ("definition", p.definition),
            ("unchanged_by", p.unchanged_by),
            ("turning", p.turning),
            ("definition_key", p.definition_key),
            ("construction", p.construction),
            ("key", p.key),
            ("group", p.group),
        ] {
            assert_eq!(
                row[field].as_str(),
                Some(value),
                "{}: the table's `{field}` differs from the fixture's",
                p.name
            );
        }
    }
}

#[test]
fn the_six_are_the_ontologys_in_its_order() {
    let names: Vec<&str> = PRIMITIVES.iter().map(|p| p.name).collect();
    assert_eq!(names, ["Point", "Line", "Angle", "Curve", "Wave", "Enclosure"]);
    for p in PRIMITIVES.iter() {
        assert_eq!(by_name(p.name), Some(p));
    }
    assert_eq!(by_name("Circle"), None, "the Circle is the Enclosure's ideal, not a seventh primitive");
}

#[test]
fn each_mark_is_a_primitive_and_keeps_its_group() {
    for m in Mark::ALL {
        assert_eq!(
            m.group(),
            m.primitive().group,
            "{:?}: the placement channel's group differs from what a turn and a mirror leave unchanged \
             at the primitive's chosen settings",
            m
        );
    }
    assert_eq!(Mark::Circle.primitive().name, "Enclosure");
    assert_eq!(Mark::Wave.primitive().name, "Wave");
}

#[test]
fn each_node_type_but_the_slot_is_a_primitive() {
    for (t, name) in [
        (NodeType::Point, "Point"),
        (NodeType::Line, "Line"),
        (NodeType::Angle, "Angle"),
        (NodeType::Curve, "Curve"),
        (NodeType::Enclosure, "Enclosure"),
    ] {
        assert_eq!(t.primitive().map(|p| p.name), Some(name));
    }
    assert!(NodeType::VariableSlot.primitive().is_none());
}

#[test]
fn keys_are_written_in_the_key_alphabet() {
    const DIGITS: &str = "256789CDJKLNPTVX";
    for p in PRIMITIVES.iter() {
        let symbol: &[usize] = &[6, 6, 8, 4, 4, 6];
        let concept: &[usize] = &[8, 8];
        for (key, header, blocks) in [(p.key, "1.24", symbol), (p.definition_key, "1.0", concept)] {
            let mut parts = key.split('-');
            assert_eq!(parts.next(), Some(header), "{}: `{key}` has another header", p.name);
            let rest: Vec<&str> = parts.collect();
            let lengths: Vec<usize> = rest.iter().map(|b| b.len()).collect();
            assert_eq!(lengths, blocks, "{}: `{key}` has other blocks", p.name);
            assert!(
                rest.iter().all(|b| b.chars().all(|c| DIGITS.contains(c))),
                "{}: `{key}` has a digit outside {DIGITS}",
                p.name
            );
        }
    }
}

#[test]
fn no_text_in_the_table_lays_a_word_on_a_primitive() {
    let words = [
        "core", "void", "field", "order", "chaos", "alpha", "omega", "event", "continuity", "existence",
        "relation", "quality", "process", "concept", "flux",
    ];
    for p in PRIMITIVES.iter() {
        for text in [p.definition, p.unchanged_by, p.turning] {
            let lower = text.to_lowercase();
            for w in words {
                assert!(!lower.contains(w), "{}: `{text}` carries `{w}`", p.name);
            }
        }
    }
}
