//! Combinatorial maps — the coarse-graining fixed point.
//!
//! Seven independent lines of research converged on this object (see `STATE-OF-PLAY.md` §10):
//! it is what survives coarse-graining, it unifies separation with incidence, and grounding
//! regions in its faces makes spatial reasoning decidable.
//!
//! A combinatorial map is a triple `(D, σ, α)`:
//!
//! - `D` — **darts**, the directed half-edges. Each undirected edge contributes two.
//! - `σ` — the **vertex permutation**: the cyclic order of darts around each vertex.
//! - `α` — the **edge involution**: pairs each dart with its opposite.
//!
//! Then everything else is an orbit:
//!
//! | Object | Orbits of |
//! |---|---|
//! | vertices | `σ` |
//! | edges | `α` |
//! | **faces** | `φ = σ ∘ α` |
//!
//! By the Heffter–Edmonds principle the rotation system determines the embedding up to
//! homeomorphism, which is why this is the fixed point rather than merely a convenient encoding.
//!
//! # What GIR does not currently carry
//!
//! `Gir` stores edges as an unordered `Vec<Edge>`. **A rotation system is strictly more information
//! than that** — it is the cyclic order of edges at each vertex, and GIR has no field for it.
//! [`CombinatorialMap::from_gir`] therefore uses edge insertion order as the rotation, which is
//! **arbitrary**. Any face structure it reports is the face structure *of that arbitrary choice*.
//! Callers with real geometry should use [`CombinatorialMap::from_rotations`] and supply the
//! angular order.

use crate::types::gir::Gir;
use crate::types::node::NodeId;
use std::collections::HashMap;

/// A directed half-edge. Darts `2i` and `2i+1` are the two halves of edge `i`.
pub type Dart = usize;

/// A graph embedded on an orientable surface, given combinatorially.
#[derive(Debug, Clone, PartialEq)]
pub struct CombinatorialMap {
    /// `sigma[d]` — the next dart counter-clockwise around the same vertex.
    sigma: Vec<Dart>,
    /// Vertex label for each dart's origin, in insertion order.
    dart_origin: Vec<NodeId>,
    /// Number of darts (always even: two per edge).
    n_darts: usize,
}

impl CombinatorialMap {
    /// The edge involution: swaps the two darts of an edge.
    #[inline]
    fn alpha(d: Dart) -> Dart {
        d ^ 1
    }

    /// The face permutation `φ = σ ∘ α`.
    #[inline]
    fn phi(&self, d: Dart) -> Dart {
        self.sigma[Self::alpha(d)]
    }

    /// Build from explicit rotations: for each vertex, its incident darts in cyclic order.
    ///
    /// This is the honest constructor — a rotation system is data, and this asks for it.
    pub fn from_rotations(rotations: Vec<(NodeId, Vec<Dart>)>, n_darts: usize) -> Self {
        let mut sigma = vec![0; n_darts];
        let mut dart_origin = vec![String::new(); n_darts];
        for (vertex, darts) in &rotations {
            for (i, &d) in darts.iter().enumerate() {
                sigma[d] = darts[(i + 1) % darts.len()];
                dart_origin[d] = vertex.clone();
            }
        }
        CombinatorialMap {
            sigma,
            dart_origin,
            n_darts,
        }
    }

    /// Build from a [`Gir`], using **edge insertion order** as the rotation.
    ///
    /// The rotation is therefore **arbitrary** — see the module note. This is useful for
    /// structural checks (degree, connectivity) that do not depend on the rotation, and
    /// misleading for face structure, which does.
    pub fn from_gir(gir: &Gir) -> Self {
        let mut incident: HashMap<NodeId, Vec<Dart>> = HashMap::new();
        let mut order: Vec<NodeId> = Vec::new();
        for (i, e) in gir.edges.iter().enumerate() {
            let (d0, d1) = (2 * i, 2 * i + 1);
            for (v, d) in [(&e.source, d0), (&e.target, d1)] {
                if !incident.contains_key(v) {
                    order.push(v.clone());
                }
                incident.entry(v.clone()).or_default().push(d);
            }
        }
        let rotations = order
            .into_iter()
            .map(|v| {
                let darts = incident.get(&v).cloned().unwrap_or_default();
                (v, darts)
            })
            .collect();
        Self::from_rotations(rotations, gir.edges.len() * 2)
    }

    /// Orbits of a permutation, as sorted dart sets.
    fn orbits(&self, next: impl Fn(&Self, Dart) -> Dart) -> Vec<Vec<Dart>> {
        let mut seen = vec![false; self.n_darts];
        let mut out = Vec::new();
        for start in 0..self.n_darts {
            if seen[start] {
                continue;
            }
            let mut orbit = Vec::new();
            let mut d = start;
            loop {
                seen[d] = true;
                orbit.push(d);
                d = next(self, d);
                if d == start {
                    break;
                }
            }
            out.push(orbit);
        }
        out
    }

    /// Vertices, as orbits of `σ`.
    pub fn vertices(&self) -> Vec<Vec<Dart>> {
        self.orbits(|m, d| m.sigma[d])
    }

    /// Faces, as orbits of `φ = σ ∘ α`. This is face tracing.
    pub fn faces(&self) -> Vec<Vec<Dart>> {
        self.orbits(|m, d| m.phi(d))
    }

    /// Number of undirected edges.
    pub fn edge_count(&self) -> usize {
        self.n_darts / 2
    }

    /// Local degree of the vertex containing `dart` — the junction-axis coordinate.
    ///
    /// Degree is a **topological** invariant (see `research/notes/024-junction-axis/`), so this
    /// is well defined regardless of how the rotation was chosen.
    pub fn degree(&self, dart: Dart) -> usize {
        let mut n = 0;
        let mut d = dart;
        loop {
            n += 1;
            d = self.sigma[d];
            if d == dart {
                break;
            }
        }
        n
    }

    /// The vertex label a dart originates from.
    pub fn origin(&self, dart: Dart) -> &str {
        &self.dart_origin[dart]
    }

    /// The degree sequence, sorted ascending. A rotation-independent invariant.
    pub fn degree_sequence(&self) -> Vec<usize> {
        let mut degrees: Vec<usize> = self.vertices().iter().map(|orbit| orbit.len()).collect();
        degrees.sort_unstable();
        degrees
    }

    /// Euler characteristic `V − E + F`.
    ///
    /// Equals 2 for a connected map on the sphere. Lower values indicate higher genus,
    /// or a disconnected map.
    pub fn euler_characteristic(&self) -> i64 {
        self.vertices().len() as i64 - self.edge_count() as i64 + self.faces().len() as i64
    }

    /// Genus, assuming the map is connected: `g = (2 − χ) / 2`.
    ///
    /// Returns `None` when `2 − χ` is odd, which indicates the map is not connected and the
    /// formula does not apply — rather than silently returning a wrong genus.
    pub fn genus(&self) -> Option<u32> {
        let d = 2 - self.euler_characteristic();
        if d < 0 || d % 2 != 0 {
            return None;
        }
        Some((d / 2) as u32)
    }
}

/// Where a component sits, for a **disconnected** configuration.
///
/// # Why this exists
///
/// A rotation system determines an embedding **only for a connected graph** (Heffter–Edmonds).
/// For a disconnected configuration it does not, because the *relative placement* of components —
/// which one lies inside which face of another — is not recoverable from the rotations alone.
///
/// Without it, [`CombinatorialMap::faces`] treats each component as embedded on its own sphere:
/// two disjoint triangles trace **four** faces rather than the **three** they bound in the plane,
/// and `χ = 2c` rather than the correct `1 + c`. The result is *decidable and wrong*, which is
/// worse than undecidable because nothing signals it.
///
/// # The data
///
/// For each component: one of its own darts on its **outer** face, and — unless the component is at
/// top level — a dart on the face of the container it sits inside. Choosing an outer face is
/// choosing a point at infinity; combinatorially, no face is distinguished, so this is genuinely
/// extra information rather than something derivable.
#[derive(Debug, Clone, Default, PartialEq)]
pub struct Nesting {
    /// `(dart on this component's outer face, dart on the containing face)`.
    /// `None` container means the component sits in the unbounded region.
    placements: Vec<(Dart, Option<Dart>)>,
}

impl Nesting {
    /// All components at top level — the common case of several separate strokes.
    pub fn all_top_level(outer_darts: Vec<Dart>) -> Self {
        Nesting {
            placements: outer_darts.into_iter().map(|d| (d, None)).collect(),
        }
    }

    /// Place a component (identified by a dart on its outer face) inside a given face.
    pub fn place(mut self, outer: Dart, inside: Dart) -> Self {
        self.placements.push((outer, Some(inside)));
        self
    }
}

impl CombinatorialMap {
    /// Canonical id of the face containing `dart` — the smallest dart in its `φ`-orbit.
    fn face_id(&self, dart: Dart) -> Dart {
        let mut min = dart;
        let mut d = self.phi(dart);
        while d != dart {
            min = min.min(d);
            d = self.phi(d);
        }
        min
    }

    /// Faces of a possibly-disconnected configuration, given its nesting.
    ///
    /// Traces faces per component, then **identifies each component's outer face with the face it
    /// sits in**. Top-level components share the unbounded face. This is the planar face set, and
    /// it satisfies `V − E + F = 1 + c`.
    pub fn faces_planar(&self, nesting: &Nesting) -> Vec<Vec<Dart>> {
        let raw = self.faces();
        // union-find over face ids
        let mut parent: std::collections::HashMap<Dart, Dart> = raw
            .iter()
            .map(|f| {
                let id = *f.iter().min().unwrap();
                (id, id)
            })
            .collect();
        fn find(p: &mut std::collections::HashMap<Dart, Dart>, x: Dart) -> Dart {
            let mut r = x;
            while p[&r] != r {
                r = p[&r];
            }
            let mut c = x;
            while p[&c] != c {
                let n = p[&c];
                p.insert(c, r);
                c = n;
            }
            r
        }

        // every top-level component shares one unbounded face
        let mut unbounded: Option<Dart> = None;
        for (outer, container) in &nesting.placements {
            let a = self.face_id(*outer);
            let target = match container {
                Some(c) => self.face_id(*c),
                None => match unbounded {
                    Some(u) => u,
                    None => {
                        unbounded = Some(a);
                        a
                    }
                },
            };
            let (ra, rt) = (find(&mut parent, a), find(&mut parent, target));
            if ra != rt {
                parent.insert(ra, rt);
            }
        }

        let mut merged: std::collections::HashMap<Dart, Vec<Dart>> =
            std::collections::HashMap::new();
        for f in raw {
            let root = find(&mut parent, *f.iter().min().unwrap());
            merged.entry(root).or_default().extend(f);
        }
        let mut out: Vec<Vec<Dart>> = merged.into_values().collect();
        out.iter_mut().for_each(|f| f.sort_unstable());
        out.sort();
        out
    }

    /// Euler characteristic using the planar face set: `V − E + F`, which is `1 + c`.
    pub fn euler_characteristic_planar(&self, nesting: &Nesting) -> i64 {
        self.vertices().len() as i64 - self.edge_count() as i64
            + self.faces_planar(nesting).len() as i64
    }
}

impl CombinatorialMap {
    /// The mirror image: every rotation reversed.
    ///
    /// Reflection is the *only* arbitrary choice a rotation system leaves open — a receiver who does
    /// not share the sender's orientation convention sees either this map or its mirror, and nothing
    /// else. That is the ℤ/2 in `ROTATION-MINIMIZES-CONVENTION`.
    pub fn mirror(&self) -> CombinatorialMap {
        // reversing sigma: sigma_rev[sigma[d]] = d
        let mut sigma = vec![0; self.n_darts];
        for d in 0..self.n_darts {
            sigma[self.sigma[d]] = d;
        }
        CombinatorialMap {
            sigma,
            dart_origin: self.dart_origin.clone(),
            n_darts: self.n_darts,
        }
    }

    /// A cheap invariant: the degree sequence together with the sorted multiset of face sizes.
    ///
    /// **Not a complete isomorphism invariant.** Two non-isomorphic maps can share a signature, so
    /// [`Self::convention_ambiguity`] may report `1` (achiral) for a map that is in fact chiral.
    /// That direction *understates* ambiguity, which is the safe direction for the bound but makes
    /// the achiral detection approximate. A complete test needs canonical-form computation.
    fn signature(&self) -> (Vec<usize>, Vec<usize>) {
        let mut faces: Vec<usize> = self.faces().iter().map(|f| f.len()).collect();
        faces.sort_unstable();
        (self.degree_sequence(), faces)
    }

    /// How many distinct readings a receiver faces who shares **no** orientation convention.
    ///
    /// `1` when the map is achiral under [`Self::signature`], otherwise `2`.
    ///
    /// **The bound of 2 is structural, not empirical:** a rotation system has exactly two
    /// orientations — keep σ or reverse it — so reflection is the only free choice. The ℤ/2
    /// structure is what `mirror_is_an_involution_and_preserves_degree` actually tests; this
    /// function is a consequence of it rather than independent evidence for it.
    pub fn convention_ambiguity(&self) -> usize {
        if self.signature() == self.mirror().signature() {
            1
        } else {
            2
        }
    }
}

/// Readings a receiver faces for a **label-based** encoding with `k` distinct labels and no shared
/// alphabet: every permutation of the alphabet is a consistent reading.
///
/// This is the Sₙ side of the comparison. It is a function rather than a method because it does not
/// depend on the map at all — which is itself the point: label cost is set by the alphabet, not by
/// the structure.
pub fn label_ambiguity(k: usize) -> u128 {
    (1..=k as u128).product()
}

// ---------------------------------------------------------------------------------------------
// The grammar core (spec/grammar-core.md; research/notes/056).
//
// Well-formedness and composition DERIVED from the substrate rather than designed:
//   W1/W2 — what it takes to BE a combinatorial map at all (`validate`)
//   O1 place    — disjoint union + a Nesting placement; the chosen face is CONTENT
//   O2 connect  — add an edge; the insertion points in each rotation are CONTENT (they select
//                 faces — the load-bearing detail of notes/046)
//   O3 subdivide — insert a degree-2 vertex; SEMANTICALLY INERT at the fixed point, which is
//                 the machine-checked form of "metric detail dies before the fixed point"
//
// The only convention residue at this layer is the global orientation Z/2 already measured by
// `convention_ambiguity`. Every other choice an operation takes is meaning, not convention.
// ---------------------------------------------------------------------------------------------
impl CombinatorialMap {
    /// W1/W2 — structural well-formedness: σ is a vertex-preserving permutation over an even
    /// number of darts. These are not design choices; they are what it takes to be a map.
    pub fn validate(&self) -> Result<(), Vec<String>> {
        let mut errors = Vec::new();
        if !self.n_darts.is_multiple_of(2) {
            errors.push(format!(
                "W2: {} darts — α needs an even count",
                self.n_darts
            ));
        }
        if self.sigma.len() != self.n_darts || self.dart_origin.len() != self.n_darts {
            errors.push("W1: sigma/origin tables do not cover the dart set".into());
        }
        let mut hit = vec![false; self.n_darts];
        for d in 0..self.n_darts {
            let s = self.sigma[d];
            if s >= self.n_darts {
                errors.push(format!("W1: sigma[{d}] = {s} out of range"));
                continue;
            }
            if hit[s] {
                errors.push(format!("W1: sigma not injective at image {s}"));
            }
            hit[s] = true;
            if self.dart_origin[d] != self.dart_origin[s] {
                errors.push(format!("W1: sigma moves dart {d} across vertices"));
            }
        }
        if errors.is_empty() {
            Ok(())
        } else {
            Err(errors)
        }
    }

    /// Number of connected components (darts under σ and α). `0` for the empty map.
    pub fn components(&self) -> usize {
        let mut parent: Vec<usize> = (0..self.n_darts).collect();
        fn find(p: &mut [usize], mut x: usize) -> usize {
            while p[x] != x {
                p[x] = p[p[x]];
                x = p[x];
            }
            x
        }
        for d in 0..self.n_darts {
            let (a, b) = (find(&mut parent, d), find(&mut parent, self.sigma[d]));
            if a != b {
                parent[a] = b;
            }
            let (a, b) = (find(&mut parent, d), find(&mut parent, Self::alpha(d)));
            if a != b {
                parent[a] = b;
            }
        }
        (0..self.n_darts)
            .filter(|&d| find(&mut parent, d) == d)
            .count()
    }

    /// A cycle on `n` vertices — the closed curve. Promoted from the test helper because the
    /// grammar composes with it (`O1` + a bounded-face placement is "enclosure").
    pub fn cycle(n: usize) -> CombinatorialMap {
        let mut rotations: Vec<(NodeId, Vec<Dart>)> = Vec::new();
        for v in 0..n {
            let incoming = 2 * ((v + n - 1) % n) + 1;
            let outgoing = 2 * v;
            rotations.push((format!("v{v}"), vec![outgoing, incoming]));
        }
        CombinatorialMap::from_rotations(rotations, 2 * n)
    }

    /// A path of `n` edges — the open stroke. Its endpoints are the **degree-1 free ends** that
    /// note 024 derived and the legacy inventory never named.
    pub fn path(n: usize) -> CombinatorialMap {
        assert!(n >= 1, "a path needs at least one edge");
        let mut rotations: Vec<(NodeId, Vec<Dart>)> = Vec::new();
        rotations.push(("v0".into(), vec![0]));
        for v in 1..n {
            rotations.push((format!("v{v}"), vec![2 * v - 1, 2 * v]));
        }
        rotations.push((format!("v{n}"), vec![2 * n - 1]));
        CombinatorialMap::from_rotations(rotations, 2 * n)
    }

    /// O1 — juxtaposition. The categorical coproduct: `other`'s darts are offset by
    /// `self.n_darts`. *Where* the new component sits — which face of which component — is not
    /// part of this operation: it is carried by [`Nesting`], because placement is content.
    pub fn disjoint_union(&self, other: &CombinatorialMap) -> CombinatorialMap {
        let off = self.n_darts;
        let mut sigma = self.sigma.clone();
        sigma.extend(other.sigma.iter().map(|&d| d + off));
        let mut dart_origin = self.dart_origin.clone();
        dart_origin.extend(other.dart_origin.iter().map(|o| format!("{o}+{off}")));
        CombinatorialMap {
            sigma,
            dart_origin,
            n_darts: self.n_darts + other.n_darts,
        }
    }

    /// O2 — connection. Adds one edge between the vertex of `da` and the vertex of `db`,
    /// inserting the new darts immediately after `da` and `db` in their rotations.
    ///
    /// The insertion points are **content**: they select which faces the new edge splits —
    /// exactly the mechanism by which a dummy edge carries nesting information back into σ
    /// (notes/046, `a_dummy_edge_replaces_the_nesting_structure`).
    pub fn connect(&self, da: Dart, db: Dart) -> CombinatorialMap {
        assert!(da < self.n_darts && db < self.n_darts, "darts out of range");
        assert_ne!(
            da, db,
            "self-insertion at one dart is not defined in the core grammar"
        );
        let n = self.n_darts;
        let mut sigma = self.sigma.clone();
        sigma.push(0);
        sigma.push(0);
        sigma[n] = sigma[da];
        sigma[da] = n;
        sigma[n + 1] = sigma[db];
        sigma[db] = n + 1;
        let mut dart_origin = self.dart_origin.clone();
        dart_origin.push(self.dart_origin[da].clone());
        dart_origin.push(self.dart_origin[db].clone());
        CombinatorialMap {
            sigma,
            dart_origin,
            n_darts: n + 2,
        }
    }

    /// O3 — subdivision. Splits the edge of `d` with a fresh degree-2 vertex.
    ///
    /// **Semantically inert at the fixed point**: faces, genus and connectivity are unchanged —
    /// the machine-checked form of "a triangle and a square are the same object" (notes/022:
    /// metric detail dies before the fixed point). Verified by `subdividing_a_triangle_gives_a_square`.
    pub fn subdivide(&self, d: Dart) -> CombinatorialMap {
        assert!(d < self.n_darts, "dart out of range");
        let db = Self::alpha(d); // the far half of the edge being split
        let n = self.n_darts;
        // Rebuild rotations: db moves to the fresh vertex; a fresh dart n+1 replaces db at its
        // old vertex; fresh dart n sits at the new vertex paired with n+1... α is positional,
        // so the pairing works out as: edge {d, db} becomes u—w, edge {n, n+1} becomes w—v.
        let mut rotations: Vec<(NodeId, Vec<Dart>)> = self
            .vertices()
            .into_iter()
            .map(|orbit| {
                let name = self.dart_origin[orbit[0]].clone();
                let darts = orbit
                    .into_iter()
                    .map(|x| if x == db { n + 1 } else { x })
                    .collect();
                (name, darts)
            })
            .collect();
        rotations.push((format!("s{n}"), vec![db, n]));
        CombinatorialMap::from_rotations(rotations, n + 2)
    }

    /// A **presentation change**: renumber edges by `edge_perm` and optionally swap the two darts
    /// of edge `i` when `flip[i]`. This is an isomorphism of maps — it commutes with α by
    /// construction — and models a receiver who samples the same drawing with different bookkeeping.
    ///
    /// One generator of the reading class 𝔽₀ (spec/reading-invariance-v1.md).
    pub fn relabel(&self, edge_perm: &[usize], flip: &[bool]) -> CombinatorialMap {
        let e = self.edge_count();
        assert_eq!(edge_perm.len(), e, "edge_perm must cover the edges");
        assert_eq!(flip.len(), e, "flip must cover the edges");
        let f = |d: Dart| -> Dart {
            let (i, s) = (d / 2, d % 2);
            let s2 = if flip[i] { 1 - s } else { s };
            2 * edge_perm[i] + s2
        };
        let mut sigma = vec![0; self.n_darts];
        let mut dart_origin = vec![String::new(); self.n_darts];
        for d in 0..self.n_darts {
            sigma[f(d)] = f(self.sigma[d]);
            dart_origin[f(d)] = self.dart_origin[d].clone();
        }
        CombinatorialMap {
            sigma,
            dart_origin,
            n_darts: self.n_darts,
        }
    }

    /// The invariants the reading-invariance program tracks: components, face count, genus, and
    /// the multiset of degrees ≠ 2. Each is stable under all three 𝔽₀ generators — relabeling
    /// (isomorphism), mirror (orbit reversal), and subdivision (adds only degree-2 vertices).
    pub fn essential_invariants(&self) -> (usize, usize, Option<u32>, Vec<usize>) {
        (
            self.components(),
            self.faces().len(),
            self.genus(),
            self.degree_sequence()
                .into_iter()
                .filter(|&d| d != 2)
                .collect(),
        )
    }

    /// Enclosure, as a derived composite: an `n`-cycle around `inner` = O1 + a placement into
    /// the cycle's bounded face. "Circling something" is not a new primitive — it is
    /// juxtaposition plus the content-bearing choice of *which* face.
    ///
    /// Returns the composed map and the nesting that reads it in the plane: the cycle at top
    /// level with its odd-orbit face outward, `inner` placed inside the even-orbit face.
    /// (Which orbit is "outer" is the point-at-infinity datum of the planar reading — carried
    /// explicitly, per notes/032.)
    pub fn enclose(
        inner: &CombinatorialMap,
        inner_outer_dart: Dart,
        n: usize,
    ) -> (CombinatorialMap, Nesting) {
        let ring = CombinatorialMap::cycle(n);
        let off = ring.n_darts;
        let composed = ring.disjoint_union(inner);
        let nesting = Nesting::all_top_level(vec![1]) // odd orbit outward
            .place(inner_outer_dart + off, 0); // inner sits in the even-orbit (bounded) face
        (composed, nesting)
    }
}


// ─── Automorphisms of the map ─────────────────────────────────────────────────
//
// WHY THIS EXISTS (research/notes/069)
//   The repo computes invariants of the formal object; the companion Cosmic Codex measures
//   features of the drawn figure. The two corpora shared exactly ONE field (`components`).
//   Aut(map) is the object that connects them: for a map, the orientation-preserving
//   automorphisms are the combinatorial rotations and the orientation-reversing ones are the
//   mirrors — which is precisely what the Codex records as `symmetry` and `mirror_axes`.
//   Neither corpus had it (automorphism appeared twice in this repo and not at all there).
//
// WHAT IS AND IS NOT CAPTURED
//   A combinatorial map is DISCRETE, so continuous symmetry is not representable. The Codex
//   records `symmetry: "inf"` for Point and Circle; no Aut(map) computation can return that,
//   and the bridge is therefore defined only on figures with finite symmetry. That is a scope
//   condition on the bridge, not a defect in this code.
//
//   These are symmetries of the map on its surface. For a PLANAR drawing the realizable
//   rotations are the subgroup that also fixes the outer face; see `planar_symmetry`.

/// The automorphism group of a [`CombinatorialMap`], as explicit dart permutations.
#[derive(Debug, Clone, PartialEq)]
pub struct MapAutomorphisms {
    /// Permutations `φ` with `φσ = σφ` and `φα = αφ` — orientation-preserving (rotations).
    pub preserving: Vec<Vec<Dart>>,
    /// Permutations `φ` with `φσ = σ⁻¹φ` and `φα = αφ` — orientation-reversing (mirrors).
    pub reversing: Vec<Vec<Dart>>,
    /// The search hit its step budget; the lists may be incomplete. Never silently ignored.
    pub truncated: bool,
}

impl MapAutomorphisms {
    /// `|Aut⁺|` — the number of combinatorial rotations.
    pub fn rotation_order(&self) -> usize {
        self.preserving.len()
    }

    /// `|Aut⁻|` — the number of orientation-reversing automorphisms.
    pub fn mirror_count(&self) -> usize {
        self.reversing.len()
    }

    /// A map with no orientation-reversing automorphism is chiral: its mirror image is not
    /// reachable by any rotation. The Codex derives exactly one chiral mark (the Wave).
    pub fn is_chiral(&self) -> bool {
        self.reversing.is_empty()
    }

    /// `|Aut|` — the full group order, as the size of the UNION. When σ is an involution the
    /// two lists coincide and the union is the shorter answer; summing would double it.
    pub fn order(&self) -> usize {
        let mut all: std::collections::BTreeSet<&Vec<Dart>> = self.preserving.iter().collect();
        all.extend(self.reversing.iter());
        all.len()
    }

    /// True when every orientation-reversing automorphism is also orientation-preserving —
    /// i.e. σ is an involution, so the map cannot distinguish a mirror from a rotation.
    pub fn mirror_coincides_with_rotation(&self) -> bool {
        !self.preserving.is_empty() && self.preserving == self.reversing
    }
}

/// Default propagation-step budget for the automorphism search.
pub const AUT_DEFAULT_BUDGET: usize = 4_000_000;

impl CombinatorialMap {
    /// `σ⁻¹`, as a lookup table.
    fn sigma_inverse(&self) -> Vec<Dart> {
        let mut inv = vec![0; self.n_darts];
        for d in 0..self.n_darts {
            inv[self.sigma[d]] = d;
        }
        inv
    }

    /// Assign `φ(d) = image` and force every consequence of the σ and α constraints.
    ///
    /// Returns `false` on contradiction — either `φ` was already assigned elsewhere for some
    /// dart, or the candidate image is already taken (which would break injectivity).
    fn propagate_aut(
        &self,
        sigma_target: &[Dart],
        phi: &mut [Dart],
        used: &mut [bool],
        d: Dart,
        image: Dart,
    ) -> bool {
        let unassigned = usize::MAX;
        let mut stack = vec![(d, image)];
        while let Some((x, y)) = stack.pop() {
            if phi[x] != unassigned {
                if phi[x] != y {
                    return false;
                }
                continue;
            }
            if used[y] {
                return false;
            }
            phi[x] = y;
            used[y] = true;
            // σ: φ(σ(x)) = sigma_target(φ(x)).  sigma_target is σ for the preserving case
            // and σ⁻¹ for the reversing case — the only difference between the two searches.
            stack.push((self.sigma[x], sigma_target[y]));
            // α: φ(α(x)) = α(φ(x)).  Edges pair the same way under either orientation.
            stack.push((Self::alpha(x), Self::alpha(y)));
        }
        true
    }

    /// Backtracking enumeration. Darts are assigned in index order; each unassigned dart's
    /// image is guessed and propagated, which fixes its whole connected component at once.
    /// Disconnected maps are handled naturally — the next free dart opens the next component.
    fn enumerate_aut(
        &self,
        sigma_target: &[Dart],
        phi: &mut Vec<Dart>,
        used: &mut Vec<bool>,
        out: &mut Vec<Vec<Dart>>,
        budget: &mut usize,
    ) -> bool {
        let unassigned = usize::MAX;
        match (0..self.n_darts).find(|&d| phi[d] == unassigned) {
            None => {
                out.push(phi.clone());
                true
            }
            Some(d0) => {
                for candidate in 0..self.n_darts {
                    if used[candidate] {
                        continue;
                    }
                    if *budget == 0 {
                        return false;
                    }
                    *budget -= 1;
                    let saved_phi = phi.clone();
                    let saved_used = used.clone();
                    if self.propagate_aut(sigma_target, phi, used, d0, candidate)
                        && !self.enumerate_aut(sigma_target, phi, used, out, budget)
                    {
                        return false;
                    }
                    phi.clone_from(&saved_phi);
                    used.clone_from(&saved_used);
                }
                true
            }
        }
    }

    /// The automorphism group, with the default step budget.
    pub fn automorphisms(&self) -> MapAutomorphisms {
        self.automorphisms_within(AUT_DEFAULT_BUDGET)
    }

    /// The automorphism group, with an explicit step budget.
    ///
    /// An automorphism of a connected map is determined by the image of a single dart, so the
    /// search is small in practice; the budget exists so a pathological input degrades
    /// visibly (`truncated`) rather than hanging.
    pub fn automorphisms_within(&self, budget: usize) -> MapAutomorphisms {
        let unassigned = usize::MAX;
        let sigma_fwd = self.sigma.clone();
        let sigma_inv = self.sigma_inverse();
        let mut truncated = false;
        let mut groups: Vec<Vec<Vec<Dart>>> = Vec::with_capacity(2);

        for target in [&sigma_fwd, &sigma_inv] {
            let mut phi = vec![unassigned; self.n_darts];
            let mut used = vec![false; self.n_darts];
            let mut out = Vec::new();
            let mut remaining = budget;
            if !self.enumerate_aut(target, &mut phi, &mut used, &mut out, &mut remaining) {
                truncated = true;
            }
            groups.push(out);
        }

        let reversing = groups.pop().unwrap_or_default();
        let preserving = groups.pop().unwrap_or_default();

        // NOT deduplicated, deliberately. Aut⁺ and Aut⁻ are COSETS: disjoint when σ ≠ σ⁻¹, and
        // IDENTICAL when σ is an involution (every vertex of degree ≤ 2), because then the
        // reversing condition is the preserving condition. Subtracting the overlap — which an
        // earlier version of this function did, to avoid "double counting" — reported a single
        // edge as having no mirror and therefore as CHIRAL, which is plainly false. Chirality is
        // `Aut⁻` being EMPTY, and emptiness is destroyed by that subtraction exactly in the cases
        // where the map is most obviously amphichiral. `order()` takes the union instead.
        MapAutomorphisms {
            preserving,
            reversing,
            truncated,
        }
    }

    /// The symmetries realizable by a **planar drawing**: those automorphisms that also fix
    /// the set of outer darts, since a rotation or reflection of the page cannot move the
    /// unbounded region into a bounded one.
    ///
    /// Returns `(rotation_order, mirror_count)`.
    pub fn planar_symmetry(&self, nesting: &Nesting) -> (usize, usize) {
        let aut = self.automorphisms();

        // The unbounded region: every dart on the outer face of a component that nothing
        // contains. A rotation or reflection of the page maps that region to itself, so an
        // automorphism realizable by a planar drawing must preserve this dart set.
        let mut unbounded = std::collections::BTreeSet::new();
        for &(outer, container) in &nesting.placements {
            if container.is_none() {
                let mut d = outer;
                loop {
                    unbounded.insert(d);
                    d = self.phi(d);
                    if d == outer {
                        break;
                    }
                }
            }
        }

        // With no nesting information there is no distinguished face, so nothing is excluded
        // and the planar answer is the full combinatorial one. Said rather than silently done.
        if unbounded.is_empty() {
            return (aut.rotation_order(), aut.mirror_count());
        }

        let fixes_unbounded = |p: &Vec<Dart>| -> bool {
            unbounded
                .iter()
                .all(|&d| p.get(d).is_some_and(|&img| unbounded.contains(&img)))
        };
        (
            aut.preserving.iter().filter(|p| fixes_unbounded(p)).count(),
            aut.reversing.iter().filter(|p| fixes_unbounded(p)).count(),
        )
    }
}

// ─── The same map: a canonical code, cycles included ──────────────────────────
//
// WHY THIS EXISTS (FAILURES.md F-006; research/notes/017, section F; src/equal.rs)
//   A rotation system fixes the cyclic order of darts at every vertex, so an isomorphism of a
//   connected map is fixed by the image of one dart: σ and α carry that one choice to every other
//   dart. A walk from a dart that numbers darts in the order α and σ reach them therefore writes
//   the component the same way from any dart an isomorphism carries it to, and the least such
//   walk over the component's darts is a canonical code for it. Whether two maps are the same up
//   to renumbering is decided by comparing codes, in at most D walks of D steps for D darts, and
//   cycles change nothing. Graphs that carry their rotation are the decidable subset for cyclic
//   graphs the equality code stands on. GIR does not carry its rotation (the module note), so a
//   GIR's map answers only the counts that do not depend on it.

/// One dart's line in a walk code: the walk numbers of `α(d)` and `σ(d)`, and the dart's label.
pub type CodeLine = (usize, usize, String);

impl CombinatorialMap {
    /// The darts of each connected component (under σ and α), each list in the order a walk
    /// from its least dart reaches them.
    pub fn component_darts(&self) -> Vec<Vec<Dart>> {
        let mut seen = vec![false; self.n_darts];
        let mut out = Vec::new();
        for start in 0..self.n_darts {
            if seen[start] {
                continue;
            }
            seen[start] = true;
            let mut comp = vec![start];
            let mut i = 0;
            while i < comp.len() {
                let d = comp[i];
                for next in [Self::alpha(d), self.sigma[d]] {
                    if !seen[next] {
                        seen[next] = true;
                        comp.push(next);
                    }
                }
                i += 1;
            }
            out.push(comp);
        }
        out
    }

    /// The walk code of the component holding `start`: darts numbered in the order a walk over α
    /// then σ reaches them, each written as the numbers of its α- and σ-images and its label.
    fn walk_code(&self, start: Dart, labels: &[String]) -> Vec<CodeLine> {
        let unseen = usize::MAX;
        let mut num = vec![unseen; self.n_darts];
        num[start] = 0;
        let mut order = vec![start];
        let mut i = 0;
        while i < order.len() {
            let d = order[i];
            for next in [Self::alpha(d), self.sigma[d]] {
                if num[next] == unseen {
                    num[next] = order.len();
                    order.push(next);
                }
            }
            i += 1;
        }
        order
            .iter()
            .map(|&d| (num[Self::alpha(d)], num[self.sigma[d]], labels[d].clone()))
            .collect()
    }

    /// The canonical code with a label on every dart: for each component the least walk code
    /// over its darts, and the components' codes sorted. Two maps have the same code exactly
    /// when a renumbering of darts carries one onto the other, keeping σ, α and the labels.
    pub fn canonical_code_labelled(&self, labels: &[String]) -> Vec<Vec<CodeLine>> {
        assert_eq!(labels.len(), self.n_darts, "one label per dart");
        let mut codes: Vec<Vec<CodeLine>> = self
            .component_darts()
            .iter()
            .map(|comp| {
                comp.iter()
                    .map(|&d| self.walk_code(d, labels))
                    .min()
                    .expect("a component has a dart")
            })
            .collect();
        codes.sort();
        codes
    }

    /// The canonical code of the map alone: vertex names are bookkeeping and are set aside.
    pub fn canonical_code(&self) -> Vec<Vec<CodeLine>> {
        self.canonical_code_labelled(&vec![String::new(); self.n_darts])
    }

    /// The same map up to renumbering its darts (an orientation-preserving isomorphism).
    pub fn same_map(&self, other: &CombinatorialMap) -> bool {
        self.n_darts == other.n_darts && self.canonical_code() == other.canonical_code()
    }

    /// The same map up to renumbering and reversing every rotation (an isomorphism that may
    /// reverse orientation): the one choice a receiver without the sender's orientation faces.
    pub fn same_map_up_to_mirror(&self, other: &CombinatorialMap) -> bool {
        self.same_map(other) || self.same_map(&other.mirror())
    }
}

#[cfg(test)]
mod tests {
    // ─── Automorphisms ───────────────────────────────────────────────────────
    //
    // Hand-checkable cases. Each expected value is group theory, not a recording of what the
    // code printed: the triangle and square maps have |Aut| = 6 and 8 (D3, D4), the 3-star has
    // 3 rotations and 3 distinct mirrors, and two disjoint edges give 2·2·2 = 8.

    fn triangle_map() -> CombinatorialMap {
        CombinatorialMap::from_rotations(
            vec![
                ("v0".into(), vec![0, 5]),
                ("v1".into(), vec![1, 2]),
                ("v2".into(), vec![3, 4]),
            ],
            6,
        )
    }

    fn star3_map() -> CombinatorialMap {
        CombinatorialMap::from_rotations(
            vec![
                ("c".into(), vec![0, 2, 4]),
                ("l1".into(), vec![1]),
                ("l2".into(), vec![3]),
                ("l3".into(), vec![5]),
            ],
            6,
        )
    }

    /// The "+" of cross(Line,Line): a degree-4 centre with four free ends.
    fn plus_map() -> CombinatorialMap {
        CombinatorialMap::from_rotations(
            vec![
                ("c".into(), vec![0, 2, 4, 6]),
                ("n".into(), vec![1]),
                ("e".into(), vec![3]),
                ("s".into(), vec![5]),
                ("w".into(), vec![7])
            ],
            8,
        )
    }

    #[test]
    fn single_edge_is_not_chiral() {
        // Regression: an earlier version subtracted the Aut⁺/Aut⁻ overlap and reported a bare
        // edge as chiral. σ is the identity here, so the cosets coincide and the mirror set is
        // the rotation set — emptiness, which is what chirality means, must survive that.
        let m = CombinatorialMap::from_rotations(
            vec![("a".into(), vec![0]), ("b".into(), vec![1])],
            2,
        );
        let a = m.automorphisms();
        assert_eq!(a.rotation_order(), 2);
        assert_eq!(a.mirror_count(), 2);
        assert!(!a.is_chiral());
        assert!(a.mirror_coincides_with_rotation());
        assert_eq!(a.order(), 2, "union, not sum");
        assert!(!a.truncated);
    }

    #[test]
    fn triangle_and_square_are_dihedral() {
        let t = triangle_map().automorphisms();
        assert_eq!(t.order(), 6, "D3");
        assert!(t.mirror_coincides_with_rotation(), "all vertices degree 2, so σ is an involution");

        let sq = CombinatorialMap::from_rotations(
            vec![
                ("v0".into(), vec![0, 7]),
                ("v1".into(), vec![1, 2]),
                ("v2".into(), vec![3, 4]),
                ("v3".into(), vec![5, 6]),
            ],
            8,
        );
        assert_eq!(sq.automorphisms().order(), 8, "D4");
    }

    #[test]
    fn star_has_disjoint_rotation_and_mirror_cosets() {
        // The centre has degree 3, so σ is a 3-cycle and σ⁻¹ ≠ σ: the cosets are disjoint and
        // |Aut| is their sum. Contrast the triangle, which also has order 6 by coincidence.
        let a = star3_map().automorphisms();
        assert_eq!(a.rotation_order(), 3);
        assert_eq!(a.mirror_count(), 3);
        assert!(!a.mirror_coincides_with_rotation());
        assert_eq!(a.order(), 6, "D3, as disjoint cosets");
    }

    #[test]
    fn disconnected_maps_are_handled() {
        // Two disjoint edges: swap within each edge, and swap the edges. 2·2·2 = 8.
        let m = CombinatorialMap::from_rotations(
            vec![
                ("a".into(), vec![0]),
                ("b".into(), vec![1]),
                ("c".into(), vec![2]),
                ("d".into(), vec![3]),
            ],
            4,
        );
        assert_eq!(m.automorphisms().rotation_order(), 8);
    }

    // ─── The bridge to the Codex's measured features ─────────────────────────

    #[test]
    fn bridge_agrees_on_a_maximally_symmetric_figure() {
        // cross(Line,Line) — the "+", Codex orbit 91, measured symmetry = 4, mirror_axes = 4.
        let a = plus_map().automorphisms();
        assert_eq!(a.rotation_order(), 4, "matches Codex `symmetry`");
        assert_eq!(a.mirror_count(), 4, "matches Codex `mirror_axes`");
        assert!(!a.mirror_coincides_with_rotation(), "degree-4 centre, so the cosets are disjoint");
    }

    #[test]
    fn bridge_is_an_upper_bound_not_an_identity() {
        // close(Angle) — Codex orbit 24, measured symmetry = 1, mirror_axes = 1: an ISOCELES
        // triangle. The map of a 3-cycle has |Aut⁺| = 6 whatever the edge lengths, because a
        // combinatorial map carries no metric. So map symmetry BOUNDS drawn symmetry; it does
        // not compute it. Equality holds exactly when the drawing realizes the combinatorial
        // symmetry, as the "+" above does.
        let map_rotations = triangle_map().automorphisms().rotation_order();
        let codex_measured_symmetry = 1;
        assert!(
            map_rotations >= codex_measured_symmetry,
            "map symmetry must bound the drawn symmetry"
        );
        assert!(
            map_rotations > codex_measured_symmetry,
            "and here the bound is strict — the metric information is simply absent"
        );
    }



    /// A map from an explicit σ permutation; α is the fixed pairing `d ^ 1`.
    fn from_sigma(sigma: &[Dart]) -> CombinatorialMap {
        let n = sigma.len();
        let mut seen = vec![false; n];
        let mut rots = Vec::new();
        for s in 0..n {
            if seen[s] {
                continue;
            }
            let mut orbit = Vec::new();
            let mut d = s;
            loop {
                seen[d] = true;
                orbit.push(d);
                d = sigma[d];
                if d == s {
                    break;
                }
            }
            rots.push((format!("v{s}"), orbit));
        }
        CombinatorialMap::from_rotations(rots, n)
    }

    /// Every σ permutation on `n` darts, i.e. every map on `n` darts.
    fn all_sigmas(n: usize) -> Vec<Vec<usize>> {
        let mut out = Vec::new();
        let mut cur: Vec<usize> = (0..n).collect();
        fn go(k: usize, cur: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) {
            if k == cur.len() {
                out.push(cur.clone());
                return;
            }
            for i in k..cur.len() {
                cur.swap(k, i);
                go(k + 1, cur, out);
                cur.swap(k, i);
            }
        }
        go(0, &mut cur, &mut out);
        out
    }

    #[test]
    fn a_loop_beside_two_edges_is_chiral() {
        // The POSITIVE chirality case. Without it `is_chiral()` had only ever been observed
        // returning false, so the branch that matters was untested. Found by exhaustive search
        // (note 069): degrees 1, 2, 4, 1 — a path A–B–C with a LOOP at C and a pendant C–D.
        // C's rotation is (3,4,5,6), so the loop sits to ONE SIDE of the other two edges;
        // mirroring reverses the cyclic order and moves it to the other side, and no rotation
        // brings it back. Hence an empty mirror coset with a non-empty rotation coset.
        let m = from_sigma(&[0, 2, 1, 4, 5, 6, 3, 7]);
        let a = m.automorphisms();
        assert_eq!(m.degree_sequence(), vec![1, 1, 2, 4]);
        assert!(a.is_chiral(), "no orientation-reversing automorphism exists");
        assert_eq!(a.mirror_count(), 0);
        assert!(a.rotation_order() >= 1, "the identity is always a rotation");
        assert!(!a.mirror_coincides_with_rotation());
        assert!(!a.truncated);
    }

    #[test]
    fn chirality_needs_more_than_six_darts() {
        // Exhaustive over every map on 4 and 6 darts: none is chiral. Eight is the first dart
        // count that admits one — note 069 counts 8448, searched in release and not re-run here.
        for n in [4usize, 6] {
            let chiral = all_sigmas(n)
                .into_iter()
                .filter(|p| from_sigma(p).automorphisms().is_chiral())
                .count();
            assert_eq!(chiral, 0, "no chiral map exists on {n} darts");
        }
    }

    #[test]
    fn placement_handedness_is_invisible_to_the_map() {
        // The Codex locates chirality in PLACEMENT — "A-beside-B and B-beside-A are
        // enantiomorphs" — which makes non-commutativity and handedness one claim. A
        // combinatorial map records no placement, so both orders give the SAME map. The
        // Codex's chirality source is therefore not representable here, in the same class as
        // `symmetry: "inf"` and stroke count; chirality on this side must come from the
        // rotation system, as the loop case above does.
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
        let (x, y) = (a_then_b.automorphisms(), b_then_a.automorphisms());
        assert_eq!(a_then_b.degree_sequence(), b_then_a.degree_sequence());
        assert_eq!(x.rotation_order(), y.rotation_order());
        assert_eq!(x.mirror_count(), y.mirror_count());
        assert!(
            !x.is_chiral(),
            "neither order is chiral on its own, which is why placement is where it lives"
        );
    }


    #[test]
    fn planar_symmetry_respects_the_unbounded_region() {
        // With no nesting there is no distinguished face, so the planar answer is the full one.
        let t = triangle_map();
        let full = t.automorphisms();
        assert_eq!(
            t.planar_symmetry(&Nesting::default()),
            (full.rotation_order(), full.mirror_count())
        );
        // Naming an outer face can only remove automorphisms, never add them.
        let (rot, mir) = t.planar_symmetry(&Nesting::all_top_level(vec![0]));
        assert!(rot <= full.rotation_order() && mir <= full.mirror_count());
        assert!(rot >= 1, "the identity always survives");
    }


    use super::*;

    /// The public constructor, re-exported for the tests. There was a private duplicate here that
    /// SHADOWED `CombinatorialMap::cycle`, so `provenance` strings naming `map.rs::tests::*`
    /// pointed at a code path that was not the public API (cold-reader finding, notes/060).
    use CombinatorialMap as _CM;
    fn cycle(n: usize) -> CombinatorialMap {
        _CM::cycle(n)
    }

    #[test]
    fn triangle_has_two_faces() {
        let m = cycle(3);
        assert_eq!(m.vertices().len(), 3, "V");
        assert_eq!(m.edge_count(), 3, "E");
        // Jordan: a simple closed curve separates the plane into exactly two components.
        assert_eq!(m.faces().len(), 2, "F — inside and outside");
    }

    #[test]
    fn cycles_satisfy_euler_and_are_genus_zero() {
        for n in 3..8 {
            let m = cycle(n);
            assert_eq!(m.euler_characteristic(), 2, "V-E+F for {n}-cycle");
            assert_eq!(m.genus(), Some(0), "{n}-cycle is planar");
        }
    }

    #[test]
    fn every_vertex_of_a_cycle_has_degree_two() {
        let m = cycle(5);
        assert_eq!(m.degree_sequence(), vec![2, 2, 2, 2, 2]);
    }

    #[test]
    fn jordan_separation_holds_for_every_simple_closed_curve() {
        // ENCLOSURE-IS-DISTINCTION, as an executable check rather than an assertion.
        for n in 3..12 {
            assert_eq!(
                cycle(n).faces().len(),
                2,
                "a simple closed curve must yield exactly two faces"
            );
        }
    }

    /// Theta graph: two vertices joined by three parallel edges.
    ///
    /// `second` is the rotation at vertex `b`. Traversing `b` in the *opposite* sense to `a`
    /// gives the planar embedding; traversing it the same way embeds on the torus.
    fn theta(second: Vec<Dart>) -> CombinatorialMap {
        CombinatorialMap::from_rotations(
            vec![("a".to_string(), vec![0, 2, 4]), ("b".to_string(), second)],
            6,
        )
    }

    #[test]
    fn theta_graph_planar_embedding_has_three_faces() {
        // Degree sequence [3,3] — degree-3 junctions, the cell the single-curve
        // classification could not see (note 023).
        let m = theta(vec![1, 5, 3]); // opposite orientation at b
        assert_eq!(m.degree_sequence(), vec![3, 3], "two degree-3 junctions");
        assert_eq!(m.vertices().len(), 2);
        assert_eq!(m.edge_count(), 3);
        assert_eq!(
            m.faces().len(),
            3,
            "theta graph bounds three faces in the plane"
        );
        assert_eq!(m.euler_characteristic(), 2);
        assert_eq!(m.genus(), Some(0));
    }

    #[test]
    fn the_same_graph_on_a_torus_has_one_face() {
        // The rotation *is* the embedding. Traversing both vertices in the same sense
        // takes the identical graph onto the torus — same vertices, same edges, same
        // degree sequence, different surface.
        //
        // This test exists because the planar test above was originally written with this
        // rotation and failed. The code was right; the expectation was wrong.
        let m = theta(vec![1, 3, 5]); // same orientation at b
        assert_eq!(
            m.degree_sequence(),
            vec![3, 3],
            "degree is rotation-independent"
        );
        assert_eq!(m.faces().len(), 1);
        assert_eq!(m.euler_characteristic(), 0);
        assert_eq!(m.genus(), Some(1), "genus 1 — the torus");
    }

    /// Two disjoint triangles, as one map.
    fn two_triangles() -> CombinatorialMap {
        // Edges 0,1,2 form triangle A on v0..v2; edges 3,4,5 form triangle B on v3..v5.
        let mut rotations: Vec<(NodeId, Vec<Dart>)> = Vec::new();
        for (base, off) in [(0usize, 0usize), (3, 3)] {
            for i in 0..3 {
                let v = base + i;
                let outgoing = 2 * (off + i);
                let incoming = 2 * (off + (i + 2) % 3) + 1;
                rotations.push((format!("v{v}"), vec![outgoing, incoming]));
            }
        }
        CombinatorialMap::from_rotations(rotations, 12)
    }

    #[test]
    fn degree_sequence_cannot_see_connectivity() {
        // A hexagon and two disjoint triangles have the SAME degree sequence.
        // Connectivity is therefore an axis the junction axis does not capture —
        // see research/notes/032-axis-audit/.
        let hex = cycle(6);
        let tris = two_triangles();
        assert_eq!(
            hex.degree_sequence(),
            tris.degree_sequence(),
            "same degree sequence: [2;6]"
        );
        assert_eq!(hex.vertices().len(), tris.vertices().len());
        assert_eq!(hex.edge_count(), tris.edge_count());

        // The face counts do distinguish them — but NOT in the way a planar reading expects.
        assert_eq!(hex.faces().len(), 2, "hexagon: inside and outside");
        assert_eq!(
            tris.faces().len(),
            4,
            "two triangles trace FOUR faces, not three: the map treats each component as \
             embedded on its own sphere, so the two 'outside' faces are never identified"
        );
        assert_eq!(hex.euler_characteristic(), 2, "connected planar: chi = 2");
        assert_eq!(
            tris.euler_characteristic(),
            4,
            "chi = 2c for c components — two separate spheres, not one plane"
        );
        // Heffter-Edmonds is stated for CONNECTED graphs. For a disconnected configuration the
        // rotation system does not determine a single-surface embedding: the relative nesting of
        // components is information the map does not carry. See FAILURES.md F-025.
        assert_eq!(hex.genus(), Some(0));
        assert_eq!(
            tris.genus(),
            None,
            "genus formula does not apply to a disconnected map"
        );
    }

    #[test]
    fn nesting_recovers_the_correct_planar_face_count() {
        // Two disjoint triangles bound THREE regions in the plane: two insides and one
        // shared outside. Without nesting the map traces four (notes 032, 039).
        let m = two_triangles();
        assert_eq!(
            m.faces().len(),
            4,
            "without nesting: each component on its own sphere"
        );

        // Outer face of triangle A contains dart 1; of triangle B, dart 7. Both at top level.
        let n = Nesting::all_top_level(vec![1, 7]);
        assert_eq!(
            m.faces_planar(&n).len(),
            3,
            "with nesting: the two outer faces are identified"
        );

        // Euler for a planar graph with c components is 1 + c.
        assert_eq!(
            m.euler_characteristic_planar(&n),
            3,
            "V - E + F = 1 + c = 3"
        );
    }

    /// Two triangles joined by one **dummy edge** — the computational-geometry alternative.
    ///
    /// Mount, *CMSC 754* Lect. 10: the no-holes assumption "can be always satisfied by introducing
    /// some number of *dummy edges* joining each hole either to the outer boundary of the face, or
    /// to some other hole that has been connected to the outer boundary in this way."
    fn two_triangles_bridged() -> CombinatorialMap {
        let mut rotations: Vec<(NodeId, Vec<Dart>)> = Vec::new();
        for (base, off) in [(0usize, 0usize), (3, 3)] {
            for i in 0..3 {
                let v = base + i;
                let outgoing = 2 * (off + i);
                let incoming = 2 * (off + (i + 2) % 3) + 1;
                let mut darts = vec![outgoing, incoming];
                // Edge 6 (darts 12, 13) bridges v0 to v3. WHERE it is inserted in the rotation is
                // what selects the containing face — the nesting information, carried in sigma.
                if v == 0 {
                    darts.push(12);
                } else if v == 3 {
                    darts.push(13);
                }
                rotations.push((format!("v{v}"), darts));
            }
        }
        CombinatorialMap::from_rotations(rotations, 14)
    }

    // --- reading invariance, the 𝔽₀ floor (spec/reading-invariance-v1.md) ---

    /// Deterministic pseudo-random stream — no dependencies, reproducible failures.
    struct Lcg(u64);
    impl Lcg {
        fn next(&mut self, bound: usize) -> usize {
            self.0 = self
                .0
                .wrapping_mul(6364136223846793005)
                .wrapping_add(1442695040888963407);
            ((self.0 >> 33) as usize) % bound.max(1)
        }
    }

    /// The 𝔽₀ battery for a map: mirror, relabelings, subdivisions, and their composite.
    fn f0_battery(m: &CombinatorialMap, seed: u64) -> Vec<CombinatorialMap> {
        let mut rng = Lcg(seed);
        let e = m.edge_count();
        let mut out = vec![m.mirror()];
        for _ in 0..3 {
            // Fisher–Yates permutation of edges + random dart swaps
            let mut perm: Vec<usize> = (0..e).collect();
            for i in (1..e).rev() {
                perm.swap(i, rng.next(i + 1));
            }
            let flip: Vec<bool> = (0..e).map(|_| rng.next(2) == 1).collect();
            out.push(m.relabel(&perm, &flip));
        }
        let mut sub = m.clone();
        for _ in 0..3 {
            let d = rng.next(sub.n_darts);
            sub = sub.subdivide(d);
        }
        out.push(sub.clone());
        // the composite: subdivide, then relabel, then mirror
        let e2 = sub.edge_count();
        let mut perm: Vec<usize> = (0..e2).collect();
        for i in (1..e2).rev() {
            perm.swap(i, rng.next(i + 1));
        }
        let flip: Vec<bool> = (0..e2).map(|_| rng.next(2) == 1).collect();
        out.push(sub.relabel(&perm, &flip).mirror());
        out
    }

    #[test]
    fn reading_invariance_holds_for_the_presentation_class() {
        // The 𝔽₀ floor of READING-INVARIANCE-TARGET: for every reading generated by
        // relabeling, mirror and subdivision, the essential invariants are unchanged.
        let subjects: Vec<CombinatorialMap> = vec![
            cycle(3),
            cycle(6),
            two_triangles(),
            CombinatorialMap::path(2),
            cycle(3).disjoint_union(&cycle(3)).connect(0, 6),
        ];
        for (i, m) in subjects.iter().enumerate() {
            let base = m.essential_invariants();
            for (j, reading) in f0_battery(m, 0xA11CE + i as u64).iter().enumerate() {
                assert!(
                    reading.validate().is_ok(),
                    "subject {i}, reading {j}: valid"
                );
                assert_eq!(
                    reading.essential_invariants(),
                    base,
                    "subject {i}, reading {j}: it must not matter how you look at it"
                );
            }
        }
    }

    // --- the grammar core (spec/grammar-core.md) ---

    #[test]
    fn w1_w2_validity_holds_for_construction_and_catches_corruption() {
        assert!(cycle(3).validate().is_ok(), "a well-built map validates");
        assert!(two_triangles().validate().is_ok());

        // A dart listed nowhere: sigma defaults collide, injectivity fails.
        let broken = CombinatorialMap::from_rotations(vec![("v0".into(), vec![0, 2])], 4);
        let errs = broken
            .validate()
            .expect_err("missing darts must not validate");
        assert!(
            errs.iter().any(|e| e.contains("W1")),
            "the failure names the rule"
        );
    }

    #[test]
    fn components_sees_what_degree_sequence_cannot() {
        assert_eq!(cycle(6).components(), 1);
        assert_eq!(
            two_triangles().components(),
            2,
            "same degree sequence, different count"
        );
        assert_eq!(CombinatorialMap::path(1).components(), 1);
    }

    #[test]
    fn o1_juxtaposition_is_additive_and_content_free() {
        let u = cycle(3).disjoint_union(&cycle(3));
        assert!(u.validate().is_ok());
        assert_eq!(u.components(), 2);
        assert_eq!(u.vertices().len(), 6, "V adds");
        assert_eq!(u.edge_count(), 6, "E adds");
        assert_eq!(
            u.faces().len(),
            4,
            "raw faces add — the planar reading needs Nesting"
        );
    }

    #[test]
    fn o2_connection_restores_the_heffter_edmonds_precondition() {
        // Build two disjoint triangles BY the grammar, then connect them BY the grammar —
        // reproducing the dummy-edge result through the public operations alone.
        let joined = cycle(3).disjoint_union(&cycle(3)).connect(0, 6);
        assert!(joined.validate().is_ok());
        assert_eq!(
            joined.components(),
            1,
            "connection makes it one configuration"
        );
        assert_eq!(
            joined.faces().len(),
            3,
            "three planar regions, no Nesting needed"
        );
        assert_eq!(joined.genus(), Some(0), "the genus formula applies again");
    }

    #[test]
    fn o3_subdividing_a_triangle_gives_a_square() {
        // "Metric detail dies before the fixed point," machine-checked: a triangle with one
        // subdivided edge carries exactly a square's invariants.
        let sub = cycle(3).subdivide(0);
        let square = cycle(4);
        assert!(sub.validate().is_ok());
        assert_eq!(sub.vertices().len(), square.vertices().len());
        assert_eq!(sub.edge_count(), square.edge_count());
        assert_eq!(sub.faces().len(), square.faces().len());
        assert_eq!(sub.genus(), square.genus());
        assert_eq!(sub.degree_sequence(), square.degree_sequence());
        assert_eq!(sub.components(), 1);
    }

    #[test]
    fn o3_subdivision_is_inert_for_open_strokes_too() {
        let sub = CombinatorialMap::path(1).subdivide(0);
        let two = CombinatorialMap::path(2);
        assert_eq!(
            sub.degree_sequence(),
            two.degree_sequence(),
            "free ends stay free"
        );
        assert_eq!(sub.faces().len(), two.faces().len());
        assert_eq!(sub.components(), 1);
    }

    #[test]
    fn enclosure_is_a_derived_composite_not_a_primitive() {
        // Circle a segment: the composite's planar reading has the segment co-facial with the
        // ring's bounded region — containment as a theorem, not a stipulation.
        let seg = CombinatorialMap::path(1);
        let (map, nesting) = CombinatorialMap::enclose(&seg, 0, 3);
        assert!(map.validate().is_ok());
        assert_eq!(map.components(), 2);
        let faces = map.faces_planar(&nesting);
        assert_eq!(faces.len(), 2, "inside-with-segment and outside");
        assert_eq!(map.euler_characteristic_planar(&nesting), 3, "1 + c");
        let holds = |a: Dart, b: Dart| faces.iter().any(|f| f.contains(&a) && f.contains(&b));
        assert!(
            holds(0, 6),
            "the ring's bounded orbit and the segment share a region"
        );
        assert!(
            !holds(1, 6),
            "the unbounded region does not contain the segment"
        );
    }

    #[test]
    fn a_dummy_edge_replaces_the_nesting_structure() {
        let bridged = two_triangles_bridged();

        // The bridge restores CONNECTEDNESS, which is Heffter-Edmonds' precondition (F-025).
        // So plain face tracing now works with no side structure at all.
        assert_eq!(
            bridged.faces().len(),
            3,
            "the dummy edge yields the correct planar face count from faces() alone"
        );
        assert_eq!(
            bridged.euler_characteristic(),
            2,
            "connected planar: chi = 2"
        );
        assert_eq!(bridged.genus(), Some(0), "the genus formula applies again");

        // It agrees with the Nesting route on the same configuration.
        let plain = two_triangles();
        let n = Nesting::all_top_level(vec![1, 7]);
        assert_eq!(bridged.faces().len(), plain.faces_planar(&n).len());

        // The cost, stated exactly: E is inflated by one per bridge (c - 1 in general), so any
        // edge-counting invariant must exclude dummy edges. V and F are untouched.
        assert_eq!(plain.edge_count(), 6);
        assert_eq!(bridged.edge_count(), 7, "one dummy edge for two components");
        assert_eq!(
            bridged.vertices().len(),
            plain.vertices().len(),
            "V unchanged"
        );
    }

    #[test]
    fn nesting_distinguishes_side_by_side_from_contained() {
        // Same graph, same degree sequence, same face COUNT — different structure.
        // This difference is exactly what RCC-8 needs and what the rotation system alone loses.
        let m = two_triangles();
        let side_by_side = Nesting::all_top_level(vec![1, 7]);
        let contained = Nesting::all_top_level(vec![1]).place(7, 0); // B inside A's other face

        assert_eq!(m.faces_planar(&side_by_side).len(), 3);
        assert_eq!(m.faces_planar(&contained).len(), 3, "same count");
        assert_ne!(
            m.faces_planar(&side_by_side),
            m.faces_planar(&contained),
            "different face STRUCTURE — containment is visible where the count is not"
        );
    }

    #[test]
    fn nesting_is_a_no_op_for_connected_maps() {
        // A connected map already has its correct planar faces; nesting must not change them.
        let hex = cycle(6);
        let n = Nesting::all_top_level(vec![1]);
        assert_eq!(hex.faces_planar(&n).len(), hex.faces().len(), "2");
        assert_eq!(hex.euler_characteristic_planar(&n), 2);
    }

    #[test]
    fn rotation_ambiguity_never_exceeds_two() {
        // The core of ROTATION-MINIMIZES-CONVENTION: a receiver sharing no orientation convention
        // faces at most two readings, regardless of how large the structure is.
        for n in 3..14 {
            assert!(
                cycle(n).convention_ambiguity() <= 2,
                "{n}-cycle: ambiguity must not exceed 2"
            );
        }
        assert!(theta(vec![1, 5, 3]).convention_ambiguity() <= 2);
        assert!(two_triangles().convention_ambiguity() <= 2);
    }

    #[test]
    fn symmetric_maps_are_achiral_and_cost_nothing() {
        // A cycle is its own mirror, so orientation carries no information at all.
        for n in 3..10 {
            assert_eq!(cycle(n).convention_ambiguity(), 1, "{n}-cycle is achiral");
        }
    }

    #[test]
    fn label_cost_grows_factorially_where_rotation_stays_flat() {
        // The comparison the claim rests on, made concrete.
        let rotation = cycle(8).convention_ambiguity() as u128; // <= 2
        for k in [3usize, 4, 6, 8] {
            let labels = label_ambiguity(k);
            assert!(
                labels > rotation,
                "k={k}: labels {labels} should exceed rotation {rotation}"
            );
        }
        assert_eq!(label_ambiguity(8), 40_320);
        assert!(rotation <= 2, "rotation cost is flat in structure size");
    }

    #[test]
    fn mirror_is_an_involution_and_preserves_degree() {
        // Reflection is a ℤ/2 action: applying it twice returns the original.
        let m = theta(vec![1, 5, 3]);
        assert_eq!(
            m.mirror().mirror().signature(),
            m.signature(),
            "mirror is involutive"
        );
        assert_eq!(
            m.mirror().degree_sequence(),
            m.degree_sequence(),
            "degree is reflection-invariant"
        );
    }

    #[test]
    fn origin_labels_survive_construction() {
        let m = theta(vec![1, 5, 3]);
        assert_eq!(m.origin(0), "a");
        assert_eq!(m.origin(1), "b");
    }

    #[test]
    fn rotation_changes_faces_but_not_degree() {
        // The point of the module note: degree is rotation-independent, faces are not.
        let a = CombinatorialMap::from_rotations(
            vec![("a".into(), vec![0, 2, 4]), ("b".into(), vec![1, 3, 5])],
            6,
        );
        let b = CombinatorialMap::from_rotations(
            vec![("a".into(), vec![0, 4, 2]), ("b".into(), vec![1, 3, 5])],
            6,
        );
        assert_eq!(
            a.degree_sequence(),
            b.degree_sequence(),
            "degree is topological"
        );
        assert_ne!(
            a.faces().len(),
            b.faces().len(),
            "reversing a rotation changes the embedding, hence the faces"
        );
    }
}
