---
name: policy-module-composition
description: >-
  Decide how a system's modules compose as a whole: concentric layers of trust, where untrusted input enters,
  which layer may depend on which, and how that structure is stated once and enforced so it survives many agents
  working in turn. Apply when starting a system, adding a module or a boundary, planning an Epic, or reviewing a
  phase. Pair with policy-code-composition, which governs the inside of each module.
metadata:
  kind: policy
  applies:
    - policy-code-composition
    - principle-enforce-with-structure
    - principle-truth-is-a-compilation-target
---

# Module Composition

`policy-code-composition` decides how one module is built. This policy decides how the modules fit together, once,
for the whole system. Rules like "decode at the boundary" or "depend inward" are properties of the system: applied
module by module they look satisfied everywhere while the system as a whole still trusts input nobody checked.
Several reviews in a row each finding "one more" unchecked input or misplaced dependency is the sign that this
policy was skipped.

## Terms

- **Brand:** a marker on a value's type that only one layer can produce.
- **Layer:** the one place where a kind of input becomes trusted. Its output carries its brand, so any function
  that asks for that brand has, by its signature, received checked data.
- **Source:** a named origin of untrusted input (storage, a network answer, configuration, user callbacks). Its
  values are opaque until a layer checks them.
- **Ring:** a level of the system. Rings nest like concentric circles: outer rings face the world, inner rings
  trust what they are given. Inward means toward the most trusted ring. A ring holds layers, the ordinary modules
  that live at that level, and the rings inside it; rings inside the same ring are siblings.
- **Composition:** the stated structure: the rings, which layer sits in which ring, and what each layer accepts.
  It is kept in one place, written up front, and is both a prescription to read and a proof the code must satisfy.

## Rules

1. **Design the composition before the modules.** List every source, the layer that checks it, and the rings,
   for the whole system, before writing modules against them. A module's design cites its ring; it never chooses
   its own validation policy.
2. **Untrusted input enters only through a layer.** No code outside a layer reads a raw value; code may pass one
   along, or capture it, unread. Whatever a layer produces is trusted from then on and is never checked again.
3. **Trust flows inward.** Code in a ring may use the layers of its own ring and of the rings that enclose it,
   never those of a sibling or an inner ring. An exception is marked explicitly where it is used, never implied.
4. **Read only the brand on direct values.** A function's dependencies are the brands on its direct parameters;
   each brand names the layer, and so the ring, it depends on. What is nested inside a value is that function's
   business, not a dependency. A parameter whose type untrusted input could fit into (untyped, unconstrained or
   unbranded) is refused, without looking inside it.
5. **Trust reaches deep code by type.** Pass the checked parent, or give a meaningful field (an id, a key, a
   reference, money) its own layer so it carries its own brand. For example, code that renders a machine's states
   takes the checked machine, not a bare list of state names.
6. **Builders capture; layers check.** Helpers that assemble values for a layer record their arguments and do not
   read, check or throw. The layer that receives them decides.
7. **A layer's check must be complete,** with a schema, not field by field. The composition proves that a check
   ran and that its result cannot be faked; it does not prove the check is complete.
8. **Containers stay ordinary.** When input arrives in a container (a promise, an effect, a result), apply the
   layer inside it with the container's own mapping operation; never brand the container.
9. **A new source, layer or ring changes the composition, not one module.** It is designed and reviewed for the
   whole system, then the modules follow.
