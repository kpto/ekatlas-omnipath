"""The project's composition: its blueprint and workflow.

The values are declarations. `ekatlas blueprint`, `ekatlas workflow` and `ekatlas run` read
them and perform the requested step; importing this module builds nothing.

The one target is a file: the graph's purpose names a consumer who reads the
prior knowledge about a molecule, and a reader who diffs one published graph
against another is that consumer. No database consumer is named, so no database
target is composed.

The headered-text adapter is composed because several sources in scope are
delimited text whose column names are not the lowercase identifiers the shipped
reader addresses.
"""

from pathlib import Path

from ekatlas import (
    DEFAULT_OPERATIONS,
    DEFAULT_TOOLCHAIN,
    Blueprint,
    Workflow,
    default_languages,
    default_toolchain,
)
from ekatlas.distribution import (
    DeduplicationPlanner,
    DuckDbInstructionEmitter,
    DuckDbSqlEmitter,
    ExpressionsLanguage,
    FileConfiguration,
    FilePlanner,
)

from project.expression.regex_capture import REGEX_CAPTURE
from project.expression.split_text import SPLIT_TEXT
from project.expression.upper import UPPER
from project.modules.headered_text import (
    HeaderedTextExecutor,
    HeaderedTextPlanner,
)
from project.modules.pair_support import PairSupportEmitter
from project.modules.fasta import FastaExecutor, FastaPlanner
from project.modules.fasta_records import (
    FastaRecordsExecutor,
    FastaRecordsPlanner,
)
from project.modules.line_code import LineCodeExecutor, LineCodePlanner
from project.modules.xls import XlsExecutor, XlsPlanner
from project.modules.gmt import GmtExecutor, GmtPlanner
from project.modules.obo import OboExecutor, OboPlanner
from project.modules.rdata import RdataExecutor, RdataPlanner
from project.modules.sqlite_query import (
    SqliteQueryExecutor,
    SqliteQueryPlanner,
)
from project.modules.regex_capture_emitter import RegexCaptureEmitter
from project.modules.split_text_emitter import SplitTextEmitter
from project.modules.upper_emitter import UpperEmitter
from project.modules.xml_attributes import (
    XmlAttributesExecutor,
    XmlAttributesPlanner,
)
from project.modules.xlsx import XlsxExecutor, XlsxPlanner
from project.modules.sdf import SdfExecutor, SdfPlanner
from project.modules.quoted_records import (
    QuotedRecordsExecutor,
    QuotedRecordsPlanner,
)
from project.modules.uniprot_flatfile import (
    UniprotFlatFileExecutor,
    UniprotFlatFilePlanner,
)
from project.modules.rdf_members import RdfMembersExecutor, RdfMembersPlanner
from project.modules.archive_fields import (
    ArchiveFieldsExecutor,
    ArchiveFieldsPlanner,
)
from project.modules.pdb_uniprot import PdbUniprotExecutor, PdbUniprotPlanner
from project.modules.json_records import JsonRecordsExecutor, JsonRecordsPlanner
from project.modules.three_did import ThreeDidExecutor, ThreeDidPlanner
from project.modules.macdb import MacdbExecutor, MacdbPlanner

ROOT = Path(__file__).parent

expressions = ExpressionsLanguage(
    (*DEFAULT_OPERATIONS, SPLIT_TEXT, REGEX_CAPTURE, UPPER)
)
languages = default_languages(expressions=expressions)

blueprint = Blueprint(namespace_path=ROOT, languages=languages)

engine = DuckDbSqlEmitter(
    instruction_emitter=DuckDbInstructionEmitter()
    .with_operators(SplitTextEmitter())
    .with_operators(RegexCaptureEmitter())
    .with_operators(UpperEmitter())
    .with_row_sources(PairSupportEmitter()),
)

toolchain = default_toolchain(
    languages=languages,
    planners=(
        HeaderedTextPlanner(),
        XlsxPlanner(),
        SdfPlanner(),
        OboPlanner(),
        GmtPlanner(),
        FastaPlanner(),
        FastaRecordsPlanner(),
        LineCodePlanner(),
        XlsPlanner(),
        RdataPlanner(),
        XmlAttributesPlanner(),
        SqliteQueryPlanner(),
        QuotedRecordsPlanner(),
        UniprotFlatFilePlanner(),
        RdfMembersPlanner(),
        ArchiveFieldsPlanner(),
        PdbUniprotPlanner(),
        JsonRecordsPlanner(),
        ThreeDidPlanner(),
        MacdbPlanner(),
        # A guard, not a stage: several source rows can produce one record key, so
        # every bound record component is reduced to its distinct rows.
        DeduplicationPlanner(),
        FilePlanner(FileConfiguration("graph.jsonl")),
    ),
    executors=(
        *DEFAULT_TOOLCHAIN.executors,
        HeaderedTextExecutor(),
        XlsxExecutor(),
        SdfExecutor(),
        OboExecutor(),
        GmtExecutor(),
        FastaExecutor(),
        FastaRecordsExecutor(),
        LineCodeExecutor(),
        XlsExecutor(),
        RdataExecutor(),
        XmlAttributesExecutor(),
        SqliteQueryExecutor(),
        QuotedRecordsExecutor(),
        UniprotFlatFileExecutor(),
        RdfMembersExecutor(),
        ArchiveFieldsExecutor(),
        PdbUniprotExecutor(),
        JsonRecordsExecutor(),
        ThreeDidExecutor(),
        MacdbExecutor(),
    ),
    engine=engine,
)

workflow = Workflow(
    blueprint=blueprint,
    toolchain=toolchain,
    output_directory=ROOT.parent / "build",
)
