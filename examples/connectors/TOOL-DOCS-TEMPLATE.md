# Tool documentation template

One block per tool. The platform will later let you annotate tools in the portal. Until then, put these annotations in your docs.

## Connector: Cedar Stays *(fictional, from the guidelines' own example)*

Setup: `[auth type, scopes, base URL, test vs production credentials]`
Rate limits: `[requests/minute, burst]`
Errors: `[codes, meanings, retry guidance]`

---

### `search_rooms`
| Field | Value |
|---|---|
| Class | **Read** |
| Purpose | Return available rooms for dates, guests and cancellation preference |
| Inputs | `city`, `check_in`, `check_out`, `guests`, `max_total`, `free_cancellation` |
| Outputs | rooms with total price, currency, taxes, fees, payment timing, cancellation terms |
| Side effects | None |

### `book_room`
| Field | Value |
|---|---|
| Class | **Sensitive write** (purchase, consequential) |
| Purpose | Book the approved room and return a confirmed reservation ID |
| Inputs | `quote_id`, `guest_details`, `idempotency_key` |
| Outputs | `reservation_id`, `status` (`confirmed` \| `pending` \| `failed`), receipt |
| Side effects | Charges the user's payment method |
| Idempotency | Same `idempotency_key` never produces a second booking |
| Approval | Summarize the booking before the request. Fresh approval if price or terms change |

### `cancel_booking`
| Field | Value |
|---|---|
| Class | **Sensitive write** |
| Purpose | Cancel a reservation and report any fee or refund |
| Inputs | `reservation_id` |
| Outputs | `status`, `fee`, `refund_amount`, `refund_eta` |
