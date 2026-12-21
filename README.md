# sliding-window-rate-limiter
Python sliding window rate limiter using deque and defaultdict to control API requests per user with O(1) amortized eviction.
# Sliding Window Rate Limiter

## Overview
A Python implementation of a sliding window rate limiter
that controls the number of requests per user.

## Technologies
- Python
- Collections Deque
- Defaultdict
- Pytest

## Features
- Per-user request tracking
- Sliding time window
- Automatic expired request removal
- Efficient O(1) amortized eviction
- Supports thousands of users

## Run Tests
pytest -v
