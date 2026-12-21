from rate_limiter import RateLimiter

def test_allow_request():
    limiter = RateLimiter(3, 10)

    assert limiter.allow("user1", 1) == True
    assert limiter.allow("user1", 2) == True
    assert limiter.allow("user1", 3) == True


def test_block_request():
    limiter = RateLimiter(2, 10)

    assert limiter.allow("user1", 1) == True
    assert limiter.allow("user1", 2) == True
    assert limiter.allow("user1", 3) == False


def test_window_expiry():
    limiter = RateLimiter(2, 10)

    assert limiter.allow("user1", 1) == True
    assert limiter.allow("user1", 2) == True
    assert limiter.allow("user1", 11) == True


def test_different_users():
    limiter = RateLimiter(1, 10)

    assert limiter.allow("user1", 1) == True
    assert limiter.allow("user2", 1) == True
    assert limiter.allow("user1", 2) == False
