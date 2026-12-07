#!/usr/bin/env python3
"""Create asyncio tasks that execute random asynchronous delays."""

import asyncio

wait_random = __import__('0-basic_async_syntax').wait_random


def task_wait_random(max_delay: int) -> asyncio.Task:
    """Create and return an asyncio task that waits for a random delay."""
    return asyncio.create_task(wait_random(max_delay))
