# Test cases (Detailed)

## Registration & Login
- TC_AUTH_POS_01: Register with valid email/password — expect account created and logged in.
- TC_AUTH_POS_02: Login with valid credentials — expect My Account page with 'Logout' visible.
- TC_AUTH_NEG_01: Register with invalid email format — expect validation error displayed.
- TC_AUTH_NEG_02: Register with weak password (too short) — validation error expected.
- TC_AUTH_NEG_03: Login with wrong password — expect login failure notice.
- TC_AUTH_NEG_04: Login with empty fields — expect validation messages.

## Cart (Add/Delete)
- TC_CART_POS_01: Add a product to cart — cart count updates; product visible in cart.
- TC_CART_POS_02: Add multiple products — verify each product listed and subtotal calculation.
- TC_CART_POS_03: Remove an item — ensure removal and updated totals.
- TC_CART_NEG_01: Proceed to checkout with empty cart — expect cannot proceed / appropriate message.

## Profile / Address
- TC_PROFILE_POS_01: Add billing address valid data — saved and shown in Addresses.
- TC_PROFILE_POS_02: Edit billing address — changes persist after saving.
- TC_PROFILE_NEG_01: Add address with missing required fields — expect validation errors.
- TC_PROFILE_NEG_02: Invalid postcode format — expect rejection/validation error.

## Additional notes
- Tests use explicit waits and small atomic assertions for easier debugging.
- Negative tests assert presence of validation messages or error notices rather than silent failures.
