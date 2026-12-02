"""The curated regulatory-site asset."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "psite_reg"


class PsiteRegulatory(Asset):

    options = AssetOptions(
        name="psite_reg",
        version="unversioned",
        profile=AssetProfile(
            subject="regulatory sites on proteins and the function each is reported to affect",
            coverage=(
                "the resource's human regulatory sites, one row per protein, residue "
                "and identifier, with the function the site is reported to affect"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated modification resource, one row per site with a version "
                "line and a header block above the columns"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "skip": "3",
                "all_varchar": "true",
                "strict_mode": "false",
                "null_padding": "true",
                "quote": "none",
                "where": "lower(organism) = 'human'",
            },
            members={"regulatory_sites": "url__Regulatory_sites.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the regulatory sites the resource states, one row per protein and "
                "residue, so a consumer can read where a protein is regulated and what "
                "the site is reported to affect.",
                limitations=(
                    Limitation(
                        "The file states the function, the process and the interactions "
                        "a site affects as free-text lists; the graph reads the function "
                        "and not the other two."
                    ),
                    Limitation(
                        "The file states sites in several organisms; the graph reads the "
                        "human ones, because a residue position belongs to one protein "
                        "sequence."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one regulatory site: the protein, its residue and the "
                    "function the resource states for the site."
                ),
            ),
        ),
    )
