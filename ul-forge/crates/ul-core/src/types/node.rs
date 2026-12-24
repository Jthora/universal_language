use serde::{Deserialize, Serialize};
use std::fmt;

use super::sort::Sort;
use crate::primitives::{by_name, Primitive};

/// A unique identifier for a node within a GIR document.
pub type NodeId = String;

/// The geometric type of a node: five of the six primitives, each by its definition
/// (`crate::primitives::PRIMITIVES`), and the variable slot. The Wave is the next node type to add.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum NodeType {
    /// `•` The Point: a location with no extent.
    Point,
    /// `→` The Line: a straight run between two ends. A directed Line's two ends differ.
    Line,
    /// `∠` The Angle: two straight runs joined at one corner. `measure` is its opening.
    Angle,
    /// `~` The Curve: a run turning smoothly one way. `curvature` is how fast it turns.
    Curve,
    /// `◯ △ □` The Enclosure: a run that closes on itself, separating inside from outside; the
    /// Circle is its ideal. `shape` chooses the run.
    Enclosure,
    /// `○_x` — Variable slot for binding (co-reference).
    VariableSlot,
}

impl NodeType {
    /// The primitive this node type is, by its definition. The variable slot is none of the six.
    pub fn primitive(self) -> Option<&'static Primitive> {
        match self {
            NodeType::Point => by_name("Point"),
            NodeType::Line => by_name("Line"),
            NodeType::Angle => by_name("Angle"),
            NodeType::Curve => by_name("Curve"),
            NodeType::Enclosure => by_name("Enclosure"),
            NodeType::VariableSlot => None,
        }
    }

    /// The default sort for this geometric type, per Σ_UL grounding.
    pub fn default_sort(self) -> Sort {
        match self {
            NodeType::Point => Sort::Entity,
            NodeType::Line => Sort::Relation,
            NodeType::Angle => Sort::Modifier,
            NodeType::Curve => Sort::Relation,
            NodeType::Enclosure => Sort::Entity,
            NodeType::VariableSlot => Sort::Entity,
        }
    }
}

impl fmt::Display for NodeType {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            NodeType::Point => write!(f, "point"),
            NodeType::Line => write!(f, "line"),
            NodeType::Angle => write!(f, "angle"),
            NodeType::Curve => write!(f, "curve"),
            NodeType::Enclosure => write!(f, "enclosure"),
            NodeType::VariableSlot => write!(f, "variable_slot"),
        }
    }
}

/// The kind of assertion-level modification.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum AssertionModifierKind {
    /// Evidential — marks epistemic source (dotted frame).
    Evidential,
    /// Emphatic — marks emphasis or intensity (double frame).
    Emphatic,
    /// Hedged — marks uncertainty or tentativeness (wavy frame).
    Hedged,
}

impl fmt::Display for AssertionModifierKind {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            AssertionModifierKind::Evidential => write!(f, "evidential"),
            AssertionModifierKind::Emphatic => write!(f, "emphatic"),
            AssertionModifierKind::Hedged => write!(f, "hedged"),
        }
    }
}

/// Illocutionary force parameter φ for assertion-sort nodes (§8.1–8.7 of formal-foundations.md).
/// Encodes what act the speaker performs with the assertion: stating, asking, commanding, etc.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum PerformativeForce {
    /// Default: asserting a proposition as true.
    Assert,
    /// Requesting information (yes/no or wh-question).
    Query,
    /// Commanding or requesting action from the hearer.
    Direct,
    /// Committing the speaker to a future action (promise, vow).
    Commit,
    /// Expressing a psychological state (congratulations, condolence).
    Express,
    /// Changing institutional reality by utterance (naming, sentencing).
    Declare,
}

impl PerformativeForce {
    /// The conventional symbol for each force type.
    pub fn symbol(self) -> &'static str {
        match self {
            PerformativeForce::Assert => ".",
            PerformativeForce::Query => "?",
            PerformativeForce::Direct => "!",
            PerformativeForce::Commit => "⊢",
            PerformativeForce::Express => "♡",
            PerformativeForce::Declare => "⊨",
        }
    }
}

impl fmt::Display for PerformativeForce {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            PerformativeForce::Assert => write!(f, "assert"),
            PerformativeForce::Query => write!(f, "query"),
            PerformativeForce::Direct => write!(f, "direct"),
            PerformativeForce::Commit => write!(f, "commit"),
            PerformativeForce::Express => write!(f, "express"),
            PerformativeForce::Declare => write!(f, "declare"),
        }
    }
}

/// Shape of an enclosure node.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum EnclosureShape {
    Circle,
    Triangle,
    Square,
    Ellipse,
    Polygon,
    Freeform,
}

impl fmt::Display for EnclosureShape {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            EnclosureShape::Circle => write!(f, "circle"),
            EnclosureShape::Triangle => write!(f, "triangle"),
            EnclosureShape::Square => write!(f, "square"),
            EnclosureShape::Ellipse => write!(f, "ellipse"),
            EnclosureShape::Polygon => write!(f, "polygon"),
            EnclosureShape::Freeform => write!(f, "freeform"),
        }
    }
}

/// A node in the GIR graph — one geometric primitive instance.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct Node {
    /// Unique identifier within the document.
    pub id: NodeId,

    /// Geometric primitive type.
    #[serde(rename = "type")]
    pub node_type: NodeType,

    /// Σ_UL sort. Defaults to the type's natural sort if omitted during deserialization.
    #[serde(default = "Sort::default_from_context")]
    pub sort: Sort,

    /// A free-text label a writer attaches, such as an id. The node's construction places it;
    /// the label never does.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub label: Option<String>,

    /// Shape — only meaningful for enclosure nodes.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub shape: Option<EnclosureShape>,

    /// Direction vector `[dx, dy]` — only meaningful for line nodes.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub direction: Option<[f64; 2]>,

    /// Whether the line is directed (arrow) or undirected.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub directed: Option<bool>,

    /// Angle measure in degrees `[0, 360)` — only meaningful for angle nodes.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub measure: Option<f64>,

    /// Curvature (non-negative) — only meaningful for curve nodes.
    /// When `curvature_profile` is absent, this is the constant curvature κ.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub curvature: Option<f64>,

    /// Piecewise curvature profile κ(s) — sampled at uniform arc-length intervals.
    /// When present, overrides the scalar `curvature` field for variable-curvature curves.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub curvature_profile: Option<Vec<f64>>,

    /// Number of vertices — only meaningful for polygon enclosures.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub vertices: Option<u32>,

    /// Variable identifier — only meaningful for VariableSlot and bound-reference nodes.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub variable_id: Option<String>,

    /// Assertion modifier kind — only meaningful for assertion-level modification.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub assertion_modifier: Option<AssertionModifierKind>,

    /// Illocutionary force — only meaningful for assertion-sort nodes.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub force: Option<PerformativeForce>,
}

// We can't use serde's default with a function that takes context,
// so we handle sort defaulting in a custom impl.
impl Sort {
    /// Placeholder for serde default — returns Entity.
    /// Actual defaulting based on NodeType happens in Node::new().
    fn default_from_context() -> Sort {
        Sort::Entity
    }
}

impl Node {
    /// Create a new node with the given id and type. Sort is inferred from the type.
    pub fn new(id: impl Into<String>, node_type: NodeType) -> Self {
        Node {
            id: id.into(),
            sort: node_type.default_sort(),
            node_type,
            label: None,
            shape: None,
            direction: None,
            directed: None,
            measure: None,
            curvature: None,
            curvature_profile: None,
            vertices: None,
            variable_id: None,
            assertion_modifier: None,
            force: None,
        }
    }

    /// Create a point node.
    pub fn point(id: impl Into<String>) -> Self {
        Self::new(id, NodeType::Point)
    }

    /// Create a line node.
    pub fn line(id: impl Into<String>, directed: bool) -> Self {
        let mut node = Self::new(id, NodeType::Line);
        node.directed = Some(directed);
        node
    }

    /// Create an angle node with the given measure in degrees.
    pub fn angle(id: impl Into<String>, degrees: f64) -> Self {
        let mut node = Self::new(id, NodeType::Angle);
        node.measure = Some(degrees);
        node
    }

    /// Create a curve node with the given curvature.
    pub fn curve(id: impl Into<String>, curvature: f64) -> Self {
        let mut node = Self::new(id, NodeType::Curve);
        node.curvature = Some(curvature);
        node
    }

    /// Create an enclosure node with the given shape.
    pub fn enclosure(id: impl Into<String>, shape: EnclosureShape) -> Self {
        let mut node = Self::new(id, NodeType::Enclosure);
        node.shape = Some(shape);
        node
    }

    /// Set a label on this node.
    pub fn with_label(mut self, label: impl Into<String>) -> Self {
        self.label = Some(label.into());
        self
    }

    /// Override the sort (for transformed roles like embed/abstract).
    pub fn with_sort(mut self, sort: Sort) -> Self {
        self.sort = sort;
        self
    }

    /// Create a variable slot node for binding.
    pub fn variable_slot(id: impl Into<String>, var_id: impl Into<String>) -> Self {
        let mut node = Self::new(id, NodeType::VariableSlot);
        node.variable_id = Some(var_id.into());
        node
    }

    /// Set the illocutionary force on this node (assertion-sort only).
    pub fn with_force(mut self, force: PerformativeForce) -> Self {
        self.force = Some(force);
        self
    }
}
