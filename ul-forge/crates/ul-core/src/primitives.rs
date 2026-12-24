//! The six primitives, by their definitions.
//!
//! ONTOLOGY.md ("Symbol features") gives the six primitives as the generating set of symbol
//! features: each by its definition, what a turn and a mirror leave unchanged, and how its run
//! turns. This table carries those three texts word for word, the concept key of the definition,
//! and the construction the fluency bundle builds from the definition, with the key
//! `tools/ul_keys.py` gives that construction (scheme 1, stepping 24).
//!
//! Where a definition leaves a setting free, the construction chooses one: the Angle opens 90
//! degrees with equal arms, the Curve rises 1 and turns evenly about its middle, the Wave has two
//! lobes, and the Enclosure is the Circle. `group` is what a turn and a mirror leave unchanged at
//! those settings. At other settings it moves, and `unchanged_by` says how.
//!
//! Six is the size of the generating set, never a limit on how many symbols exist.
//!
//! `tests/primitives_tests.rs` checks this table field for field against
//! `tests/fixtures/primitives.json`, which `tools/ul_primitive_seat.py fixture` in the ul_agent
//! repository writes from the definitions and the keyer.

/// One primitive, by its definition.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Primitive {
    /// The primitive's name in the ontology's table.
    pub name: &'static str,
    /// The definition, word for word.
    pub definition: &'static str,
    /// What a turn and a mirror leave unchanged, word for word.
    pub unchanged_by: &'static str,
    /// How the run turns, word for word.
    pub turning: &'static str,
    /// The concept key of the definition text (scheme 1, header stepping 0).
    pub definition_key: &'static str,
    /// The construction string built from the definition, at stepping 24.
    pub construction: &'static str,
    /// The key of that construction, scheme 1 at stepping 24.
    pub key: &'static str,
    /// What a turn and a mirror leave unchanged at the construction's settings, as the plane
    /// symmetry group they form: O(2) for every turn and mirror, D_n for n turns and n mirrors,
    /// C_n for n turns and no mirror.
    pub group: &'static str,
}

/// The six primitives, in the ontology's order.
pub static PRIMITIVES: [Primitive; 6] = [
    Primitive {
        name: "Point",
        definition: "a location with no extent",
        unchanged_by: "every turn and mirror",
        turning: "none",
        definition_key: "1.0-D57VD8LT-NKCX67PP",
        construction: "v1 n24 z1 t0 | dot()*0",
        key: "1.24-PXX96V-56KNT9-PDK8V87X-XT98-9V8L-6TJ5C2",
        group: "O(2)",
    },
    Primitive {
        name: "Line",
        definition: "a straight run between two ends",
        unchanged_by: "a half-turn, and a mirror along it or across its middle",
        turning: "none",
        definition_key: "1.0-VV88KNX5-VJXXDP7K",
        construction: "v1 n24 z1 t0 | seg()",
        key: "1.24-67T578-V7P5JP-TX9TKDJN-C2XL-69JP-LTNDJL",
        group: "D2",
    },
    Primitive {
        name: "Angle",
        definition: "two straight runs joined at one corner",
        unchanged_by: "a mirror through the corner when its arms are equal; itself only when they differ (its mirror then differs)",
        turning: "all at the corner",
        definition_key: "1.0-9LNV699V-7T55DDVX",
        construction: "v1 n24 z1 t90 | lobe.angled(opening=90)",
        key: "1.24-67T578-LVJX5J-X7JCTNVT-TXD9-7CTT-T7KN6X",
        group: "D1",
    },
    Primitive {
        name: "Curve",
        definition: "a run turning smoothly one way",
        unchanged_by: "a mirror through its middle when its turning is even about its middle; itself only when it is uneven (its mirror then differs)",
        turning: "spread",
        definition_key: "1.0-V8KCK262-7X5265X8",
        construction: "v1 n24 z1 t90 | lobe.curved(rise=1)",
        key: "1.24-67T578-L68NPX-CKPDDTCC-C7KD-VKPL-6L92P6",
        group: "D1",
    },
    Primitive {
        name: "Wave",
        definition: "a run whose smooth turning alternates side to side",
        unchanged_by: "a half-turn when its lobes are even (its mirror then differs); a mirror through the middle lobe when they are odd",
        turning: "spread, alternating",
        definition_key: "1.0-JLVJ5VCL-JKP9NV78",
        construction: "v1 n24 z1 t0 | wave.curved(hand=-1,lobes=2,rise=1,slant=0)",
        key: "1.24-67T578-X7DNJP-T5TLKLV6-8872-2VKK-99667V",
        group: "C2",
    },
    Primitive {
        name: "Enclosure",
        definition: "a run that closes on itself, separating inside from outside; the Circle is its ideal",
        unchanged_by: "every turn and mirror (the Circle)",
        turning: "spread evenly",
        definition_key: "1.0-76TX5PKJ-289XL8LV",
        construction: "v1 n24 z1 t0 | ell(ratio=1)",
        key: "1.24-CP9C7K-2PTP82-P686NJP8-5D2L-C9DK-TX6XXJ",
        group: "O(2)",
    },
];

/// The primitive of this name, if it is one of the six.
pub fn by_name(name: &str) -> Option<&'static Primitive> {
    PRIMITIVES.iter().find(|p| p.name == name)
}
