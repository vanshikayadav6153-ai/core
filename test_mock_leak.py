import gc
import weakref

import pytest
from homeassistant.components import network
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

FINISHED: list[weakref.ref[HomeAssistant]] = []


@pytest.mark.parametrize("run", range(5))
async def test_uses_a_client_session(hass: HomeAssistant, run: int) -> None:
    async_get_clientsession(hass)
    network.async_get_loaded_adapters(hass)
    FINISHED.append(weakref.ref(hass))


def test_finished_instances_are_freed() -> None:
    gc.collect()
    alive = sum(ref() is not None for ref in FINISHED)
    assert alive <= 2
