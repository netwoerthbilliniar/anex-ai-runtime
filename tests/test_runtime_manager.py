from runtimes.runtime_manager import (
    runtime_manager,
    start_all_runtimes
)


start_all_runtimes()


print("\nSystem Status:\n")

print(
    runtime_manager.get_status()
)