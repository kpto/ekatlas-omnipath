# OmniPath upstream source data

The upstream source data that the OmniPath / pypath build consumes, one folder
per source under `sources/<resource>/`. Junk (HTML error pages), duplicate
downloads and empty folders have been removed.

Built by reconstructing pypath's download URLs from its source and fetching
them (preferring the `rescued.omnipathdb.org` mirror). No part of pypath was run.

## Catalog
See `CATALOG.tsv` for the per-source status (AVAILABLE / NOT_AVAILABLE) with the
file list and the source URL(s) for every resource.

## Totals
- sources with data : **199**
- sources unavailable: **28**
- files             : 343
- size              : 68.0 GB

## Available (199)
3did_ddi, 3did_dmi, acsn, adhesome, adrecs, alliance, almen2009, alzpathway, arn, baccin2019, bigg, bindingdb, biogrid, ca1, cancerdrugs_db, ccmap, cellcall, cellcellinteractions, cellchat, cellchatdb, cellinker_rescued, cellphonedb, cellphonedb_git, celltalkdb, celltypist, cgc, chebi, chembl, chemont, clinvar, collectri, collectri2, compartments, compleat, complex_portal, connectomedb, connectomedb2020, connectomedb2025, corum, cpad, cpdb, dbptm, ddinter, death, depod, dgidb, dip, diseases, disgenet, domino, dorothea, dorothea_git, drugcentral, elm_class, elm_depr, elm_inst, embrace, encode, ensembl, exocarta, expasy, gene2ensembl, go, goa, goslim_gen, gpcrdb, gtp, guidetopharma, gutmgene, havugimana, hid, hiii14, hmdb, hormone2cell, hpmri, hpo, hprd_all, hsm, hsn, htri, humancellmap, humap, humsavar, i3d_human, icellnet, imm1415, innatedb, intact, interpro, intogen, inweb, ipi, iptmnet, italk, kea, kegg_pws, kinclass, kinome, kirouac2010, lambert2018, li2012, lipidmaps, lmpid, lncdisease, lncrnadb, locate, lrdb, macdb, macrophage, matrisome, matrixdb, mebocost, metachatdb, metanetx, metatlas, mimp, mir2dis, mirdeathdb, mirecords, mondo, mppi, mrclinksdb, msigdb, ncrdeathdb, netpath_psimi, netpath_pw, neuronchat, nrf2ome, offsides, oreganno, panglaodb, pazar, pdb_chains, pfam_pdb, pfam_up, pfocr, phenol_explorer, phobius, phosnw, phosphatome, phosphopoint, pmidb, pro, progeny, proteinatlas, proteomemap, protmapper, psi_mi, psimi, psite_ac, psite_bp, psite_ga, psite_gl, psite_kin, psite_me, psite_p, psite_reg, psite_sm, psite_ub, pubchem, pwcommons, rami, ramp, rampdb, reactome, recon3d, refmet, rhea, scconnect, sider, signalink, signor, slc, spike, stitch, string, swisslipids, swissprot_full, switches.elm, talklr, tfcensus, topdb, transmir, trrust, twosides, unichem, unip_iso, uniprot, uniprot_basic, uniprot_idmap_ftp, uniprot_pdb, uniprot_sec, vaquerizales2009, vesiclepedia, wang, wikipathways, wikipw, wojtowicz2020, zhong2015

## Not available (28)
### Dead origin (data gone from the web)
3dcomplex_contact, 3dcomplex_correspondancy, dbptm_benchmark, instruct_offsets, negatome, netpath_bp, oreganno_old, p_elm

### Origin serves an HTML page / blocks scripts (pypath hits the same wall)
brenda, cellinker, cspa, foodb, hint, hippie, immunoglobe, imweb, mirbase, mirtarbase, nci-pid, nichenet, panther, pathbank, slctables, surfaceome, tfcheckp, trip

### Other (changed URL / per-entity API / no bulk file)
msigdb_old, vaquerizas2009
