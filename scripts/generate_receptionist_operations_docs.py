"""Render the implemented receptionist blocks without an AI documentation call."""
from datetime import datetime
from html import escape
from pathlib import Path
import re

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer
from pygments.style import Style
from pygments.token import Comment, Keyword, Name, Number, Operator, String, Text

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / 'lancedb_memory/receptionist_team/operations'
TEMPLATE = (ROOT / 'catherine_agent_sdk/basic_agent/mermaid_sequence.html').read_text()


class DarkPlus(Style):
    background_color = '#1e1e1e'
    styles = {Text:'#d4d4d4', Keyword:'#569cd6', Name.Class:'#4ec9b0', Name.Function:'#dcdcaa',
              String:'#ce9178', Number:'#b5cea8', Comment:'#6a9955', Operator:'#d4d4d4'}


ITEMS = {
    'interfaces': ('Main Interfaces', 'Small Protocol ports describe conversation, request context, assignment policy, workflow execution and observation. They import data models, not concrete HTTP, MySQL or model adapters.'),
    'conversation': ('Operational Conversation', 'A request-scoping Decorator sends every user turn through the existing conversation and memory engine. Both ordinary replies and actual ADW results are persisted and recalled.'),
    'tax_intent': ('Tax Assignment Strategy', 'A conservative Strategy recognizes explicit tax-training requests. It preserves the user instruction, refuses multiple expense IDs and avoids guessing categories. Other assignments can be registered beside it.'),
    'workflow_model': ('Workflow Model', 'A LanguageModel Decorator supplies current capabilities and assignment state on every turn. Natural requests become validated Commands that call canonical ADWs through a workflow interface.'),
    'request_context': ('Request Context', 'A ContextVar Adapter retains original user text and stable operation identity throughout the asynchronous completion, then restores the previous context.'),
    'http_client': ('Workflow HTTP Adapter', 'The HTTP Adapter crosses the dashboard boundary using validated Pydantic JSON. Stable request IDs reach canonical finance ADWs; the Observer relays work events without turning technical payloads into speech.'),
}

CLASSES = '''classDiagram
  class LanguageModel {
    <<interface>>
    complete(prompt)
  }
  class Workflows {
    <<interface>>
    state()
    execute(intent, request_id)
  }
  class TurnContext {
    <<interface>>
    bind(request)
    current()
  }
  class AssignmentPolicy {
    <<interface>>
    validate(intent, request, state)
  }
  ConversationAgent --> LanguageModel
  WorkflowModel ..|> LanguageModel
  WorkflowModel --> LanguageModel
  WorkflowModel --> Workflows
  WorkflowModel --> AssignmentPolicy
  WorkflowModel --> TurnContext
  TaxIssuesPolicy ..|> AssignmentPolicy
  ScopedTurnContext ..|> TurnContext
  OperationalConversationAgent --> TurnContext
  OperationalConversationAgent --> ConversationAgent
  DashboardWorkflows ..|> Workflows
'''

SEQUENCE = '''sequenceDiagram
  autonumber
  participant User
  participant Memory as Conversation Memory
  participant Work as Workflow Model
  participant LLM as Conversation Model
  participant State as Assignment Checkpoint
  participant ADW as Finance ADW
  participant UI as Normal Expense Editor
  User->>Memory: Natural instruction or capability question
  Memory->>Work: Complete with recalled conversation
  Work->>State: Read retained assignment checkpoint
  Work->>LLM: Current capabilities, state and actual instruction
  LLM-->>Work: Conversational answer or typed Command
  Work->>ADW: Validate and execute requested operation
  ADW-->>Work: Actual result and browser command
  Work-->>Memory: Checked reply
  Memory->>Memory: Persist original user and result
  Memory-->>User: Speak reply and show work
  User->>UI: Requested category through normal editor
  UI->>ADW: Validate, save and independently read back
  ADW-->>User: Verified stored value
'''


def diagram(title, graph):
    html = re.sub(r'<h1>.*?</h1>\s*<p>.*?</p>', f'<h1>{title}</h1><p>Implemented training interaction; live-record tools remain future work.</p>', TEMPLATE, count=1, flags=re.S)
    return re.sub(r'(<pre class="mermaid" id="mmd-source">).*?(</pre>)',
                  lambda match: match[1] + '\n' + escape(graph) + '\n' + match[2], html, count=1, flags=re.S)


def main():
    folder = ROOT / 'receptionist_operations'
    folder.mkdir(exist_ok=True)
    (folder / '_overview.html').write_text('<h1>Receptionist Operations</h1><p>Toyota remains the conversational coordinator. Typed ports connect assignments, canonical finance ADWs, retained state and the normal expense editor.</p><p>The first milestone is implemented and browser-verified against a synthetic MySQL database. Live-record operation, terminal continuity and general file/browser tools remain planned.</p>')
    formatter = HtmlFormatter(nowrap=True, style=DarkPlus)
    for key, (title, description) in ITEMS.items():
        leaf = folder / key
        leaf.mkdir(exist_ok=True)
        source = SOURCE / key / '__init__.py'
        text = source.read_text()
        (leaf / 'basic_agent.html').write_text(f'<h1>{title}</h1><p>{description}</p><p><strong>Implemented:</strong> synthetic tax-training milestone, public interfaces, and offline checks. No new specialist agent is required.</p><p>Canonical runbook: /home/adamsl/rol_finances/adws/RECEPTIONIST_INTEGRATION.md.</p>')
        modified = datetime.fromtimestamp(source.stat().st_mtime).strftime('%B, %d %H:%M:%S')
        code = highlight(text, PythonLexer(), formatter)
        (leaf / 'basic_agent.py.html').write_text(f'<h1>Source</h1><p class="placeholder">Lines: {len(text.splitlines())}&nbsp;&nbsp;Last modified: {modified}</p><p><code>{escape(str(source))}</code></p><style>.vscode-pre{{background:#1e1e1e;color:#d4d4d4;padding:20px;overflow:auto;line-height:1.6}}{formatter.get_style_defs(".vscode-pre")}</style><pre class="vscode-pre"><code>{code}</code></pre>')
        (leaf / 'mermaid_class.html').write_text(diagram('Class Diagram', CLASSES))
        (leaf / 'mermaid_sequence.html').write_text(diagram('Sequence Diagram', SEQUENCE))
        (leaf / 'basic_agent_construction_status.html').write_text('<h1>Construction Status</h1><p><strong>First milestone implemented and verified in training.</strong> The dashboard can select the assignment, open its synthetic receipt and real editor component, save a requested category through an ADW, independently read it back, and restore the checkpoint after reload.</p><p>Protocols, Pydantic boundaries, strict TypeScript browser ports, duplicate-delivery protection and stale-record checks are implemented. Live-record operation, persistent console adaptation and broad file/browser tools remain planned.</p>')
        (leaf / 'basic_agent_update_documentation.html').write_text('<h1>Documentation Evidence</h1><p>Generated locally from the mapped source and verified training architecture by scripts/generate_receptionist_operations_docs.py. No documentation model call was made. These pages describe implemented training behavior and explicitly label the remaining scope.</p>')


if __name__ == '__main__':
    main()
