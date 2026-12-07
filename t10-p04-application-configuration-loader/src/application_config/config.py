"""10.4 · Application Configuration Loader · Intermediate
Industry scenario: A service loads its configuration from JSON delivered by a config server.
Extra unknown keys appear after upgrades and must not crash the service.
Task: Create Config(host='localhost', port=8080, debug=False, tags=[]) as a dataclass. Implement
Config.from_dict that ignores unknown keys (logging a warning), to_json() using asdict, and a copy
with changed fields using dataclasses.replace.
Sample Input:
text = '{"host": "prod.db", "port": 5432, "extra": 1}'
 cfg = Config.from_dict(json.loads(text))
 print(cfg)
 print(replace(cfg, debug=True).debug)
Sample Output:
WARNING: ignoring unknown config keys: extra
 Config(host='prod.db', port=5432, debug=False, tags=[])
 True
Industry skill learned: Safe configuration handling with asdict, fields and replace.

Solution notes:
dataclasses.replace normally makes a shallow copy. __post_init__ copies
the validated string-tags list so the original and changed configuration do
not accidentally share mutable tag storage. Unknown fields are warned about,
not silently accepted as attributes.

"""

import json
import logging
from dataclasses import asdict, dataclass, field, fields, replace

logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Validated application settings with an independent tags list."""

    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not isinstance(self.host, str) or not self.host.strip():
            raise ValueError("Host must be a non-empty string")
        if type(self.port) is not int or not 1 <= self.port <= 65535:
            raise ValueError("Port must be an integer between 1 and 65535")
        if type(self.debug) is not bool:
            raise ValueError("Debug must be a bool")
        if not isinstance(self.tags, list) or not all(
            isinstance(tag, str) for tag in self.tags
        ):
            raise ValueError("Tags must be a list of strings")
        self.tags = list(self.tags)

    @classmethod
    def from_dict(cls, data):
        known = {item.name for item in fields(cls)}
        unknown = sorted(set(data) - known)
        if unknown:
            logger.warning("ignoring unknown config keys: %s", ", ".join(unknown))
        values = {key: value for key, value in data.items() if key in known}
        return cls(**values)

    def to_json(self):
        return json.dumps(asdict(self))


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    try:
        text = input("Configuration JSON [defaults]: ").strip() or "{}"
        data = json.loads(text)
        if not isinstance(data, dict):
            raise TypeError("Configuration must be a JSON object")
        config = Config.from_dict(data)
        print(config)
        print(replace(config, debug=True).debug)
        print(config.to_json())
    except (ValueError, TypeError) as error:
        print("Invalid input:", error)
