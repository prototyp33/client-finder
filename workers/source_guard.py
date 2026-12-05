from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from urllib.parse import urlparse

# Fuentes caídas / SPA documentadas en docs/architecture/mapa_fuentes_vivas.md §6
BLOCKED_HOSTS: frozenset[str] = frozenset(
    {
        "adeg.cat",
        "www.adeg.cat",
        "diaridevilanova.cat",
        "www.diaridevilanova.cat",
        "contrataciondelestado.es",
        "www.contrataciondelestado.es",
        "fegp.cat",
        "www.fegp.cat",
        "gremigarraf.eu",
        "www.gremigarraf.eu",
        "inergil.cat",
        "www.inergil.cat",
        "centredentalvilanova.com",
        "www.centredentalvilanova.com",
        "globaldetectiongroup.com",
        "www.globaldetectiongroup.com",
    }
)

BLOCKED_PATH_PREFIXES: tuple[tuple[str, str], ...] = (
    ("ted.europa.eu", "/xml"),
    ("ted.europa.eu", "/pdf"),
    ("www.eixdiari.cat", "/search.aspx"),
    ("eixdiari.cat", "/search.aspx"),
)


class SourceBlockedError(RuntimeError):
    """Fuente bloqueada por lista de exclusión o regla stop-2."""


@dataclass
class SourceGuard:
    """Registra fallos por host y aplica stop-2 sin reintentos."""

    failure_counts: dict[str, int] = field(default_factory=lambda: defaultdict(int))
    blocked_hosts: set[str] = field(default_factory=set)

    def host_of(self, url: str) -> str:
        return (urlparse(url).hostname or "").lower()

    def assert_allowed(self, url: str) -> None:
        host = self.host_of(url)
        path = urlparse(url).path.lower()
        if host in BLOCKED_HOSTS or host in self.blocked_hosts:
            raise SourceBlockedError(f"bloqueado: host excluido {host}")
        for blocked_host, prefix in BLOCKED_PATH_PREFIXES:
            if host.endswith(blocked_host) and prefix in path:
                raise SourceBlockedError(f"bloqueado: ruta excluida {host}{prefix}")
        if self.failure_counts[host] >= 2:
            self.blocked_hosts.add(host)
            raise SourceBlockedError(f"bloqueado: stop-2 en {host}")

    def record_failure(self, url: str, reason: str = "error") -> None:
        host = self.host_of(url)
        self.failure_counts[host] += 1
        if self.failure_counts[host] >= 2:
            self.blocked_hosts.add(host)
            raise SourceBlockedError(f"bloqueado: stop-2 en {host} ({reason})")

    def record_success(self, url: str) -> None:
        host = self.host_of(url)
        self.failure_counts[host] = 0


def is_pre_2009_borme_date(year: int) -> bool:
    return year < 2009


def safe_text_slice(value: object | None, limit: int = 80) -> str:
    """Precedencia correcta: (r.get('x') or '')[:80], no r.get('x') or ''[:80]."""
    return (str(value) if value is not None else "")[:limit]
