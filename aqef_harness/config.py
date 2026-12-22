"""Run configuration: where the engine is, how to authenticate as each CTS Principal,
and where the AQEF repository (CTS, schemas, validator) is checked out."""
import pathlib
import sys
from dataclasses import dataclass, field

import yaml


@dataclass
class Config:
    aqef_repo: pathlib.Path
    base_url: str
    tokens: dict
    sut_name: str
    sut_version: str
    adapter_id: str = "aqef-rest-adapter"
    capabilities_claimed: list = field(default_factory=list)
    conformance_statement: pathlib.Path | None = None
    config_format: str = "json"          # body of POST /projects: json or yaml
    wrap_project: bool = False           # body is {"project": {...}} instead of {...}
    timeout_s: float = 30.0
    loader: str = "P-APPROVER"           # Principal who loads configurations (CTS 14.1)
    delete_query: str = ""               # query that requests retention on DELETE (Appendix C §C.8)
    scripted_port: int = 9100            # where the scripted subject and Judge listen
    engine_slices_done: int = 6          # parts of a test beyond this stage are NOT_RUN
    conversation_form: str = "messages"  # fixed Evidence form the engine stores: messages or turns
    team_binding: str = "unknown"
    response_path: str = "response.{field}"   # a path into a structured Response (Volume V, Schema Validator; CT-ASM-023)
    ui_url: str | None = None            # a Reference UI under test (CTS Section 26), if any
    ui_driver: pathlib.Path | None = None   # the module that drives that UI (setup/)
    effective_contract_path: str = "configuration.contract"   # where an Execution record holds its frozen effective Contract
    cli_driver: pathlib.Path | None = None    # the module that drives a CLI under test (CT-SDK-001)
    cli_docs: pathlib.Path | None = None      # where that CLI documents its commands
    api_docs: list = field(default_factory=list)   # where the implementation documents its REST API
    ci_artifacts: pathlib.Path | None = None  # CT-REL-024/025/037: the pipeline jobs' artifacts
    ci_jobs: pathlib.Path | None = None       # the platform's record of the run (gh api .../jobs)
    ci_workflow: pathlib.Path | None = None   # the pipeline definition
    ci_action: pathlib.Path | None = None     # the integration's own configuration
    abd_docs: pathlib.Path | None = None      # where it documents its Action Boundary (CT-ABD-008, CT-TTP-002)
    sdk_drivers: dict = field(default_factory=dict)   # language -> module that drives its SDK (CT-SDK-002)
    manual_reviews: pathlib.Path | None = None   # CTS 1.8 review records (Harness Contract §13)        # from the Conformance Statement: none, or how it binds (CT-REL-039)

    @property
    def cts(self):
        return self.aqef_repo / "conformance-tests"

    def validator(self):
        """The validator module of the AQEF repository, which also holds RFC 8785 and
        the CTS inventory reader."""
        tools = str(self.cts / "harness" / "tools")
        if tools not in sys.path:
            sys.path.insert(0, tools)
        import validate  # noqa: E402
        return validate


def load(path):
    path = pathlib.Path(path)
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    base = path.parent
    def rel(p):
        return (base / p).resolve() if p else None
    return Config(
        aqef_repo=rel(d["aqef_repo"]),
        base_url=d["base_url"].rstrip("/"),
        tokens=d.get("tokens", {}),
        sut_name=d["sut"]["name"],
        sut_version=str(d["sut"]["version"]),
        adapter_id=d.get("adapter_id", "aqef-rest-adapter"),
        capabilities_claimed=d.get("capabilities_claimed", []),
        conformance_statement=rel(d.get("conformance_statement")),
        config_format=d.get("config_format", "json"),
        wrap_project=bool(d.get("wrap_project", False)),
        timeout_s=float(d.get("timeout_s", 30)),
        loader=d.get("loader", "P-APPROVER"),
        delete_query=d.get("delete_query", ""),
        scripted_port=int(d.get("scripted_port", 9100)),
        engine_slices_done=int(d.get("engine_slices_done", 6)),
        conversation_form=d.get("conversation_form", "messages"),
        team_binding=d.get("team_binding", "unknown"),
        manual_reviews=rel(d.get("manual_reviews")),
        ui_url=(d.get("ui") or {}).get("url"),
        ui_driver=rel((d.get("ui") or {}).get("driver")),
        cli_driver=rel((d.get("cli") or {}).get("driver")),
        cli_docs=rel((d.get("cli") or {}).get("docs")),
        api_docs=[rel(x) for x in ((d.get("cli") or {}).get("api_docs") or [])],
        abd_docs=rel((d.get("abd") or {}).get("docs")),
        ci_artifacts=rel((d.get("ci") or {}).get("artifacts")),
        ci_jobs=rel((d.get("ci") or {}).get("jobs")),
        ci_workflow=rel((d.get("ci") or {}).get("workflow")),
        ci_action=rel((d.get("ci") or {}).get("action")),
        sdk_drivers={k: rel(v) for k, v in (d.get("sdk") or {}).items()},
        response_path=d.get("response_path", "response.{field}"),
        effective_contract_path=d.get("effective_contract_path", "configuration.contract"),
    )
