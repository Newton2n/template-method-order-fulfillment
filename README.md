# Template Method Design Pattern — Order Processing (Python)

A simple, dependency-free Python project that demonstrates the **Template Method design pattern** through an order-processing workflow.

`BaseOrder` defines the fixed sequence of steps for processing any order. Subclasses customize only the steps that differ — packaging and shipping — while the overall workflow stays the same.

## Table of Contents

- [Overview](#overview)
- [Pattern at a Glance](#pattern-at-a-glance)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Code Walkthrough](#code-walkthrough)
- [Example Output](#example-output)
- [Getting Started](#getting-started)
- [Adding a New Order Type](#adding-a-new-order-type)
- [Design Discussion](#design-discussion)
- [License](#license)

## Overview

The **Template Method** pattern defines the skeleton of an algorithm in a base class and lets subclasses override specific steps without changing the algorithm's structure.

In this project:

- Every order follows the same six-step workflow: validate → check inventory → process payment → prepare package → ship → send confirmation.
- Normal, fragile, and express orders all share that workflow.
- Only **packaging** and **shipping** differ between order types.
- Adding a new order type means overriding just the steps that need to change — never the workflow itself.

## Pattern at a Glance

| Pattern role | Implementation in this project | Purpose |
| --- | --- | --- |
| **Template Method** | `BaseOrder.process_order(order)` | Defines the fixed order-processing sequence |
| **Base class** | `BaseOrder` | Owns the algorithm skeleton and shared steps |
| **Common steps** | `validate_order()`, `check_inventory()`, `process_payment()`, `send_confirmation()` | Inherited unchanged by every order type |
| **Overridable steps (hooks)** | `prepare_package()`, `ship_order()` | Have default behavior; subclasses may customize them |
| **Concrete classes** | `NormalOrder`, `FragileOrder`, `ExpressOrder` | Customize packaging and shipping |
| **Client** | `main.py` | Creates an order type and calls `process_order()` |

> **Hollywood Principle:** "Don't call us, we'll call you."
> `BaseOrder.process_order()` calls the subclass hooks at the right moment; subclasses never run or reorder the workflow themselves.

## Project Structure

```text
template/
├── main.py                      # Demo entry point
├── processors/
│   ├── base_order.py            # BaseOrder: template method + default hooks
│   ├── normal_order.py          # NormalOrder: uses all default steps
│   ├── fragile_order.py         # FragileOrder: custom packaging + shipping
│   └── express_order.py         # ExpressOrder: custom packaging + shipping
├── .gitignore
├── LICENSE
└── README.md
```

## How It Works

1. `main.py` creates a concrete processor, such as `FragileOrder()`.
2. It calls the inherited template method: `process_order(order)`.
3. `BaseOrder` runs the shared steps: validate, check inventory, and process payment.
4. `BaseOrder` calls `prepare_package(order)`, which resolves to the subclass override if one exists; otherwise the default runs.
5. `BaseOrder` calls `ship_order(order)` in the same way.
6. `BaseOrder` finishes with the shared confirmation step.

Subclasses control **what happens inside a step**, but never **which steps run or in what order**.

### Class Diagram

```mermaid
classDiagram
    class BaseOrder {
        +process_order(order)
        +validate_order(order)
        +check_inventory(order)
        +process_payment(order)
        +prepare_package(order)
        +ship_order(order)
        +send_confirmation(order)
    }

    class NormalOrder
    class FragileOrder {
        +prepare_package(order)
        +ship_order(order)
    }
    class ExpressOrder {
        +prepare_package(order)
        +ship_order(order)
    }

    BaseOrder <|-- NormalOrder
    BaseOrder <|-- FragileOrder
    BaseOrder <|-- ExpressOrder
```

### Workflow

```mermaid
flowchart TD
    A["process_order(order) — template method"] --> B["validate_order()"]
    B --> C["check_inventory()"]
    C --> D["process_payment()"]
    D --> E["prepare_package() — hook"]
    E --> F["ship_order() — hook"]
    F --> G["send_confirmation()"]
    G --> H["Completed"]

    classDef fixed fill:#dbeafe,stroke:#2563eb,color:#111827
    classDef hook fill:#fef3c7,stroke:#d97706,color:#111827
    class A,B,C,D,G,H fixed
    class E,F hook
```

Blue steps are fixed by `BaseOrder`. Amber steps are hooks that subclasses may override.

## Code Walkthrough

### The Template Method

Simplified excerpt from `processors/base_order.py`:

```python
class BaseOrder:

    # TEMPLATE METHOD — fixed sequence, do not override in subclasses
    def process_order(self, order):
        self.validate_order(order)        # common step
        self.check_inventory(order)       # common step
        self.process_payment(order)       # common step
        self.prepare_package(order)       # overridable hook
        self.ship_order(order)            # overridable hook
        self.send_confirmation(order)     # common step
```

The real method also prints progress messages around these calls.

### Default Hooks

`prepare_package()` and `ship_order()` are not abstract in this example. They provide sensible defaults that subclasses can reuse or replace:

```python
    def prepare_package(self, order):
        print("Preparing standard package...")

    def ship_order(self, order):
        print("Shipping through standard courier...")
```

Because the base class supplies defaults, `NormalOrder` is simply:

```python
class NormalOrder(BaseOrder):

    pass
```

In a larger codebase, you could make these hooks abstract (`abc.abstractmethod`) if every subclass must provide its own implementation.

### What Each Subclass Changes

| Subclass | `prepare_package()` | `ship_order()` |
| --- | --- | --- |
| `NormalOrder` | Inherits the default standard package | Inherits the default standard courier |
| `FragileOrder` | Adds bubble wrap, adds a fragile sticker, prepares protective packaging | Ships with careful handling |
| `ExpressOrder` | Prepares a priority package | Ships through an express courier |

### Behavior Matrix

| Step | NormalOrder | FragileOrder | ExpressOrder |
| --- | --- | --- | --- |
| `validate_order()` | Inherited | Inherited | Inherited |
| `check_inventory()` | Inherited | Inherited | Inherited |
| `process_payment()` | Inherited | Inherited | Inherited |
| `prepare_package()` | Default | Overridden | Overridden |
| `ship_order()` | Default | Overridden | Overridden |
| `send_confirmation()` | Inherited | Inherited | Inherited |

## Example Output

Running `python main.py` produces:

```text
NORMAL ORDER

Starting order processing...
Validating order...
Checking product inventory...
Processing payment...
Preparing standard package...
Shipping through standard courier...
Sending order confirmation...
Order processing completed!

FRAGILE ORDER

Starting order processing...
Validating order...
Checking product inventory...
Processing payment...
Adding bubble wrap...
Adding fragile sticker...
Preparing protective packaging...
Shipping with careful handling...
Sending order confirmation...
Order processing completed!

EXPRESS ORDER

Starting order processing...
Validating order...
Checking product inventory...
Processing payment...
Preparing priority package...
Shipping through express courier...
Sending order confirmation...
Order processing completed!
```

Notice that the first three and last two steps are identical in every case. Only the middle two steps change.

## Getting Started

### Prerequisites

- Python 3.8 or newer (tested with Python 3.14)
- No third-party packages are required.

### Run the Demo

```bash
# From the project root
python main.py
```

On some systems you may need to use `python3` instead of `python`.

## Adding a New Order Type

1. Create a new subclass of `BaseOrder` in `processors/`.
2. Override only the hooks that should behave differently.
3. Keep the method names and signatures the same as the base class.
4. Do **not** override `process_order()` — that would break the pattern.
5. Use the new class in `main.py` if you want it to run with the demo.

Example — `processors/same_day_order.py`:

```python
from processors.base_order import BaseOrder


class SameDayOrder(BaseOrder):

    def prepare_package(self, order):
        print("Preparing same-day delivery package...")

    def ship_order(self, order):
        print("Assigning the nearest delivery rider...")
```

Use it in `main.py`:

```python
from processors.same_day_order import SameDayOrder


order = {"order_id": "ORD-101", "product": "Laptop", "amount": 75000}

same_day = SameDayOrder()
same_day.process_order(order)
```

The new class automatically gets validation, inventory checking, payment processing, and confirmation from `BaseOrder`.

## Design Discussion

### Benefits

- **Single source of truth:** The workflow lives in one place — `BaseOrder.process_order()`.
- **No duplicated orchestration:** Subclasses do not repeat validation, payment, or confirmation logic.
- **Consistent behavior:** Every order type executes the same steps in the same order.
- **Focused subclasses:** Each subclass contains only the code that makes it different.
- **Open for extension:** New order types can be added without editing the base workflow.
- **Controlled extension points:** Subclasses can customize steps, but cannot accidentally reorder the process.

### Trade-offs

- **Inheritance-based:** Subclasses are tightly coupled to `BaseOrder`, so behavior cannot be swapped at runtime.
- **Ripple effects:** Adding or changing a fixed step in the base class affects every subclass.
- **Deep hierarchies:** Too many layers of subclasses can make a workflow harder to follow.
- **Contract discipline:** An override should customize a step, not change what the step means. Overrides that skip required work or print unexpected results can violate the assumptions of the template method.

### When to Use It

Use the Template Method pattern when:

- Several variants share the same overall algorithm or workflow.
- Only a few steps differ between variants.
- You want to prevent subclasses from changing the algorithm's order.
- Common steps would otherwise be duplicated across classes.

Avoid it when the whole algorithm needs to change at runtime (consider **Strategy**), or when variants differ in so many steps that a shared skeleton adds more coupling than reuse.

### Template Method vs. Strategy

| Question | Template Method | Strategy |
| --- | --- | --- |
| Reuse mechanism | Inheritance | Composition |
| What varies | Individual steps of one fixed algorithm | The entire algorithm or behavior |
| When behavior is chosen | When the subclass is defined | At runtime, by injecting a strategy object |
| Typical example | Order workflow with customizable packaging and shipping | Swapping payment providers or shipping calculators |

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
# template-method-order-fulfillment
