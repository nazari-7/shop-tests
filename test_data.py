"""Synthetic data only. No real users, accounts or payments."""
ORDER = "TEST-ORDER-1"
PRICE = 100                      # valid
EXTRA_PRICE = 50                 # valid
MIN_PRICE = 1                    # boundary: smallest accepted price
INVALID_PRICES = [0, -1, 1.5]    # zero, negative, not a whole number
