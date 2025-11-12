from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Optimize 3D printing queue according to printer priorities and constraints
    """
    # Create dataclass objects
    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)

    # Sort jobs by priority
    jobs.sort(key=lambda j: j.priority)

    print_order = []
    total_time = 0

    # Group jobs for printing
    i = 0
    while i < len(jobs):
        current_queue = []
        current_volume = 0

        # Add jobs to queue, considering constraints
        while i < len(jobs) and len(current_queue) < printer.max_items and current_volume + jobs[i].volume <= printer.max_volume:
            current_queue.append(jobs[i])
            current_volume += jobs[i].volume
            i += 1

        if not current_queue:
            i += 1
            continue

        # Calculate queue printing time
        queue_time = max(job.print_time for job in current_queue)
        total_time += queue_time

        # Extend printing order with id
        print_order.extend(job.id for job in current_queue)

    return {
        "print_order": print_order,
        "total_time": total_time
    }


# Testing 
def test_printing_optimization():
    
    # Test 1: Same priority
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Test 2: Different priorities
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  # лабораторна
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},   # дипломна
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}   # особистий проєкт
    ]

    # Test 3: Volume limits exceeding
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()
