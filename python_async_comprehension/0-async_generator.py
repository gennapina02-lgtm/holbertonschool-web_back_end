#!/usr/bin/env python3
"""Generate random numbers asynchronously using an async generator."""

import asyncio
import random
from typing import AsyncGenerator


async def async_generator() -> AsyncGenerator[float, None]:
    """Yield ten random numbers with a one-second delay between each."""
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
