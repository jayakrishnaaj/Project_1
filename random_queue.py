from typing import Any, Optional
import random
from queue import Queue


class RandomQueue(Queue):
    """A queue that supports random access operations."""
    
    def __init__(self):
        """Initialize an empty random queue using a list."""
        self._items = []
    
    def is_empty(self) -> bool:
        """Returns True if the queue contains no elements, False otherwise."""
        return len(self._items) == 0
    
    def enqueue(self, item: Any) -> bool:
        """Adds item to the end of the queue. Return True for success."""
        self._items.append(item)
        return True
    
    def dequeue(self) -> Optional[Any]:
        """Remove and return one random item from the queue (or None if the queue is empty)."""
        if self.is_empty():
            return None
        
        # Choose a random index
        random_index = random.randint(0, len(self._items) - 1)
       
        item = self._items.pop(random_index)
        return item
    
    def sample(self) -> Optional[Any]:
        """Returns a random element from the queue (or None if the queue is empty)."""
        if self.is_empty():
            return None
        
        # Return a random item without removing it
        return random.choice(self._items)
    
    def size(self) -> int:
        """Returns the number of items in the queue."""
        return len(self._items)


if __name__ == "__main__":
    # Test the RandomQueue implementation
    rq = RandomQueue()
    
    # Test empty queue
    print("Testing empty queue:")
    print(f"Is empty: {rq.is_empty()}")
    print(f"Dequeue from empty: {rq.dequeue()}")
    print(f"Sample from empty: {rq.sample()}")
    print()
    
    # Add some items
    print("Adding items: A, B, C, D, E")
    for item in ['A', 'B', 'C', 'D', 'E']:
        rq.enqueue(item)
    print(f"Is empty: {rq.is_empty()}")
    print(f"Size: {rq.size()}")
    print()
    
    # Test sample (non-destructive)
    print("Testing sample (non-destructive):")
    for i in range(3):
        print(f"Sample {i + 1}: {rq.sample()}")
    print(f"Size after sampling: {rq.size()}")
    print()

    print("Testing dequeue (destructive):")
    while not rq.is_empty():
        dequeued_item: Optional[Any] = rq.dequeue()
        print(f"Dequeued: {dequeued_item}, Remaining size: {rq.size()}")
    print()
    
    # Test with many items to verify randomness
    print("Testing randomness with 100 items:")
    for i in range(100):
        rq.enqueue(f"Item_{i}")
    
    # Sample 10 items and show they're random
    samples = [rq.sample() for _ in range(10)]
    print(f"10 random samples: {samples}")
    
    # Dequeue all and count distribution
    first_10_dequeued = [rq.dequeue() for _ in range(10)]
    print(f"First 10 dequeued: {first_10_dequeued}")
    print(f"Remaining size: {rq.size()}")