"""The generic GO slim: the subset of GO terms a consumer reads broadly."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "goslim_gen"


class GoslimGen(Asset):

    options = AssetOptions(
        name="goslim_gen",
        version="unversioned",
        profile=AssetProfile(
            subject="the generic GO slim",
            coverage=(
                "the gene-ontology terms the generic slim selects, with each term's "
                "identifier and name"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a slim shipped as an ontology file that states the selected terms"
            ),
        ),
        layout=AssetLayout(
            kind="obo",
            locator=str(SOURCES),
            format="obo",
            properties={"where": "term_id LIKE 'GO:%'"},
            members={"goslim_terms": "url__goslim_generic.obo"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the terms the generic GO slim selects, so a consumer can read "
                "which high-level terms a broad annotation is written in.",
                limitations=(
                    Limitation(
                        "The slim states the selected terms and no parents; the graph "
                        "reads the selection and takes each term's name and parent from "
                        "the ontology the terms are defined in."
                    ),
                    Limitation(
                        "The slim's terms are all defined by the gene ontology the graph "
                        "already reads, so the slim selects terms rather than adding any."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one term the slim selects."),
            ),
        ),
    )
