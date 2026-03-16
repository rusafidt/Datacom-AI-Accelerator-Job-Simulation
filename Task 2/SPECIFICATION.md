# Task 2 Specification

## Feature Request

Create a feature for the internal web app that allows users to give kudos to their colleagues. A user should be able to select another user from a list, write a short message of appreciation, and submit it. There should also be a public feed on the main dashboard where all recently submitted kudos are visible.

## Refined Requirements

### User Stories

1. As an employee, I want to select a colleague from a directory so I can send them a public kudos message.
2. As an employee, I want to write a short message of appreciation so I can recognize a colleague's contribution.
3. As an employee, I want to see a public dashboard feed of recent kudos so team recognition is visible across the company.
4. As an administrator, I want to hide or delete inappropriate kudos messages so the public feed remains professional and safe.

### Functional Requirements

1. The dashboard must show a kudos submission form and a list of recently submitted visible kudos.
2. The submission form must include:
   - Sender selection
   - Recipient selection
   - Free-text message field
3. A user cannot send kudos to themselves.
4. The message field must be required and capped at 280 characters.
5. Newly submitted kudos must appear in the public feed immediately after successful submission.
6. Only records where `is_visible = true` may appear in the public dashboard feed.
7. Administrators must have a moderation view that lists all kudos, including hidden ones.
8. Administrators must be able to:
   - Hide a message from the public feed
   - Delete a message permanently
9. The system must persist data so entries remain available after restart.

### Non-Functional Requirements

1. The prototype should be simple to run locally with minimal setup.
2. The implementation should avoid external dependencies where possible.
3. The feature should use server-side validation for all critical rules.
4. The moderation state must be enforced in the backend, not only in the UI.

## Technical Design

### Architecture

- A lightweight Python web server renders:
  - `/` for the main dashboard
  - `/admin` for moderation
- A SQLite database stores users and kudos.
- A service layer encapsulates validation and database access.

### Data Model

#### `users`

| Field | Type | Notes |
|---|---|---|
| `id` | `TEXT` | Primary key |
| `name` | `TEXT` | Display name |

#### `kudos`

| Field | Type | Notes |
|---|---|---|
| `id` | `INTEGER` | Primary key, auto-increment |
| `sender_id` | `TEXT` | Foreign key to `users.id` |
| `recipient_id` | `TEXT` | Foreign key to `users.id` |
| `message` | `TEXT` | Required, max 280 characters |
| `created_at` | `TEXT` | ISO 8601 timestamp |
| `is_visible` | `BOOLEAN` | Default `true`; supports moderation |

### Core Flows

#### Kudos Submission

1. User opens dashboard.
2. User selects sender and recipient.
3. User enters a message and submits the form.
4. Backend validates:
   - Sender exists
   - Recipient exists
   - Sender and recipient differ
   - Message is non-empty and within limit
5. Backend inserts the row with `is_visible = true`.
6. Dashboard refreshes and shows the new entry in the public feed.

#### Moderation

1. Administrator opens `/admin`.
2. System lists all kudos records with current visibility state.
3. Administrator chooses:
   - Hide: sets `is_visible = false`
   - Delete: removes the row
4. Hidden entries are removed from the public dashboard feed but remain visible to admins unless deleted.

### Risks and Constraints

1. This prototype does not implement authentication; admin access is represented as a separate route.
2. CSRF protection and richer audit logging would be required in production.
3. The current implementation uses seeded local users instead of an HR directory or SSO integration.

## Approval

Approved for implementation as the Task 2 prototype deliverable.
