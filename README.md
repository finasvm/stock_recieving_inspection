# Stock Receiving Inspection

An Odoo 18 custom module for managing incoming stock inspections. It allows warehouse users to create inspection records, select incoming stock transfers, assign inspectors, and record product-wise inspection results.

## 1. Project Overview

In warehouse operations, products received from suppliers must be inspected before they are accepted into inventory.

This module provides a structured way to record inspection details against incoming stock transfers and track the condition of individual products.

**Main objective:** Simplify incoming stock inspection and maintain product-wise quality inspection records within Odoo Inventory.

## 2. Features

### Inspection Management
- Create and manage stock inspection records.
- Link inspections to incoming stock transfers.
- Automatically populate inspection lines when an incoming transfer is selected.
- Assign multiple inspectors to an inspection.
- Record inspection dates and general notes.
- Track inspection status.

### Incoming Transfer Filtering
- The picking selection field displays only incoming transfers (`WH/IN`).
- Outgoing transfers (`WH/OUT`) are excluded using an Odoo domain.

### Product-wise Inspection
- Automatically fetch products from the selected stock transfer.
- Record received quantities.
- Record accepted quantities.
- Record damaged quantities.
- Add individual remarks for each product.

### Inspection Status

The module currently supports the following statuses:

| Status | Description |
|---|---|
| Draft | Inspection record created |
| In Progress | Inspection is being conducted |
| Approved | Inspection approved |
| Rejected | Inspection rejected |

## 3. Technical Architecture

**Framework:** Odoo 18

**Programming Language:** Python

**Database:** PostgreSQL

**Frontend:** XML Views

**ORM:** Odoo ORM

### Module Structure

```text
stock_receiving_inspection/
│
├── __init__.py
├── __manifest__.py
│
├── models/
│   ├── __init__.py
│   ├── stock_inspection.py
│   └── stock_inspection_line.py
│
├── views/
│   └── stock_inspection_views.xml
│
└── security/
    └── ir.model.access.csv
```

## 4. Database Models

### A. Stock Inspection

**Technical Model:** `stock.inspection`

Stores the main inspection document.

| Field | Type | Description |
|---|---|---|
| name | Char | Inspection reference |
| picking_id | Many2one | Related incoming stock transfer |
| inspection_date | Datetime | Inspection date |
| inspector_ids | Many2many | Assigned inspectors |
| state | Selection | Inspection status |
| notes | Text | General inspection notes |
| line_ids | One2many | Product inspection lines |

### B. Stock Inspection Line

**Technical Model:** `stock.inspection.line`

Stores product-wise inspection information.

| Field | Type | Description |
|---|---|---|
| inspection_id | Many2one | Parent inspection |
| product_id | Many2one | Product being inspected |
| received_qty | Float | Received quantity |
| accepted_qty | Float | Accepted quantity |
| damaged_qty | Float | Damaged quantity |
| remarks | Char | Product-specific remarks |

## 5. Model Relationships

The module uses the following Odoo ORM relationships:

**One2many:**

One inspection can contain multiple inspection lines.

```python
line_ids = fields.One2many(
    'stock.inspection.line',
    'inspection_id',
    string='Inspection Lines'
)
```

**Many2one:**

Each inspection line belongs to one inspection.

```python
inspection_id = fields.Many2one(
    'stock.inspection',
    string='Inspection'
)
```

**Many2one:**

Each inspection is linked to an incoming stock transfer.

```python
picking_id = fields.Many2one(
    'stock.picking',
    string='Stock Transfer'
)
```

**Many2many:**

An inspection can have multiple assigned employees.

```python
inspector_ids = fields.Many2many(
    'hr.employee',
    string='Inspectors'
)
```

## 6. Automatic Inspection Line Generation

When a user selects an incoming stock transfer, the module automatically retrieves its stock moves and generates corresponding inspection lines.

This functionality is implemented using `@api.onchange`.

```python
@api.onchange('picking_id')
def _onchange_picking_id(self):
    for inspection in self:
        inspection.line_ids = [(5, 0, 0)]

        if inspection.picking_id:
            lines = []

            for move in inspection.picking_id.move_ids:
                if move.state != 'cancel' and move.product_id:
                    lines.append((0, 0, {
                        'product_id': move.product_id.id,
                        'received_qty': move.product_uom_qty,
                    }))

            inspection.line_ids = lines
```

The generated quantity currently uses `product_uom_qty`, which represents the planned quantity of the stock move.

## 7. Incoming Transfer Domain

The picking field is restricted to incoming transfers using an XML domain.

```xml
<field name="picking_id"
       domain="[('picking_type_code', '=', 'incoming')]"/>
```

This prevents outgoing and internal transfers from appearing in the selection dropdown.

## 8. Security and Access Rights

The module uses standard Inventory User access rights.

**Security Model:** `ir.model.access.csv`

Inventory users are granted read, write, create, and delete permissions for inspection records and inspection lines.

Required module dependencies:

```python
'depends': [
    'stock',
    'hr',
],
```

## 9. Installation

### Prerequisites

- Odoo 18
- PostgreSQL
- Inventory application
- Employees application

### Installation Steps

1. Copy `stock_receiving_inspection` into your custom addons directory.
2. Ensure the custom addons directory is included in the Odoo configuration.
3. Restart the Odoo server.
4. Enable Developer Mode.
5. Open Apps.
6. Update the Apps List.
7. Search for **Stock Receiving Inspection**.
8. Install the module.

### Command-line Installation

```bash
python odoo-bin -c odoo.conf -d YOUR_DATABASE -i stock_receiving_inspection
```

To upgrade an existing installation:

```bash
python odoo-bin -c odoo.conf -d YOUR_DATABASE -u stock_receiving_inspection
```

## 10. User Workflow

1. Open the Inventory application.
2. Navigate to Stock Inspection.
3. Create a new inspection.
4. Enter the inspection reference.
5. Select an incoming stock transfer.
6. Inspection lines are automatically generated from its stock moves.
7. Assign inspectors.
8. Enter accepted and damaged quantities.
9. Add product-specific remarks.
10. Update the inspection status.

## 11. Odoo Development Concepts Demonstrated

This project demonstrates practical Odoo development concepts:

- Custom model creation using `_name`.
- Model relationships: Many2one, One2many, Many2many.
- ORM operations and relational commands.
- `@api.onchange` methods.
- XML list and form views.
- Search views and window actions.
- XML domains.
- Module dependencies.
- Access control using CSV files.
- Integration with standard Odoo Inventory models.

## 12. Future Enhancements

The following features can be developed in future iterations:

- Automatic inspection reference generation using `ir.sequence`.
- Validation of accepted and damaged quantities.
- Computed totals for accepted and damaged products.
- Inspection approval workflow.
- Prevent duplicate inspections for the same incoming transfer.
- Integration of inspection results with stock validation.
- Quality inspection reports using QWeb.
- Inspection history and reporting dashboards.
- Multi-company inspection support.

## 13. Project Goal

The goal of this project is to demonstrate the development of a practical Odoo Inventory extension using Python, XML, PostgreSQL, and the Odoo ORM.

It focuses on extending standard Odoo functionality while maintaining a modular architecture and clear business workflows.

---

**Technology:** Odoo 18 | Python | PostgreSQL | XML | Odoo ORM

**Module:** Stock Receiving Inspection

**Category:** Inventory Management / Warehouse Operations