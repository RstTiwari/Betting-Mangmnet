import time

class RateLimiter:
    def __init__(self,window_size):
        self.limit = 100
        self.window_size = window_size  # 1 minute
        self.request_count = 0
        self.window_start = time.time()

    def allow_request(self):
        current_time = time.time()

        if current_time - self.window_start >= self.window_size:
            self.window_start = current_time
            self.request_count = 0

        if self.request_count < self.limit:
            self.request_count += 1
            return True
            
        return False
    

    
rate = RateLimiter(2) #pasing the window size
for i in range(200):
    if rate.allow_request():
        print("allowed",i)
    else:
        print("not allowed",i)