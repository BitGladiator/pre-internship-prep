
import time
from functools import wraps

def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        execution_time = end_time - start_time

        print("Execution time:", execution_time, "seconds")

        return result

    return wrapper


def retry(max_attempts=3, backoff=2):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            delay = backoff

            for attempt in range(1, max_attempts + 1):

                try:
                    return func(*args, **kwargs)

                except Exception as error:

                    print("Attempt", attempt, "failed:", error)

                    if attempt == max_attempts:
                        print("All attempts failed.")
                        raise

                    print("Retrying after", delay, "seconds...")

                    time.sleep(delay)

                    delay = delay * 2

        return wrapper

    return decorator


@timer
def calculate_sum():

    total = 0

    for number in range(1, 1000000):
        total += number

    return total


print("TIMER RESULT:")
print(calculate_sum())


attempt_count = 0


@retry(max_attempts=3, backoff=2)
def fetch_data():

    global attempt_count

    attempt_count += 1

    print("Fetching data...")

    if attempt_count < 3:
        raise ValueError("Temporary error")

    return "Data fetched successfully!"


print("\nRETRY RESULT:")
print(fetch_data())
