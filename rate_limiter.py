from collections import defaultdict, deque

class RateLimiter:

    def __init__(self, max_requests, window):
        self.max_requests = max_requests
        self.window = window
        self.requests = defaultdict(deque)

    def allow(self, user_id, now):

        q = self.requests[user_id]

        while q and q[0] <= now - self.window:
            q.popleft()

        if len(q) < self.max_requests:
            q.append(now)
            return True

        return False
