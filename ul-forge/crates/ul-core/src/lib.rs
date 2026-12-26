//! # UL Core
//!
//! Core library for Universal Language: types, parser, validator, and renderer.
//!
//! The central data structure is [`Gir`] — the Glyph Intermediate Representation,
//! a typed graph with a tree spine whose node types are five of the six primitives
//! ([`primitives::PRIMITIVES`], each by its definition). The Wave is the next node type to add.

pub mod composer;
pub mod distinguished;
pub mod engine;
pub mod equal;
pub mod error;
pub mod lexicon;
pub mod map;
pub mod modal;
pub mod moves;
pub mod parser;
pub mod performative;
pub mod placement;
pub mod pragmatic;
pub mod primitives;
pub mod renderer;
pub mod types;
pub mod validator;

pub use distinguished::{default_registry, DistinguishedRegistry};
pub use error::{UlError, UlResult};
pub use primitives::{Primitive, PRIMITIVES};
pub use types::edge::{Edge, EdgeType};
pub use types::gir::Gir;
pub use types::node::{AssertionModifierKind, EnclosureShape, Node, NodeType, PerformativeForce};
pub use types::sort::Sort;

// Layout geometry (P2: exposed for ul-game and downstream consumers)
pub use renderer::{compute_layout, Connection, PositionedElement, PositionedGlyph, Shape};
