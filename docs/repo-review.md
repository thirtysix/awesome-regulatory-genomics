# Repository resolution review

Generated 2026-12-01 by `make repos`.

bio.tools records whatever links a submitter supplied, which for older entries is often only an institutional homepage. This stage looks for the source repository in bioconda recipes, Bioconductor DESCRIPTION fields, PyPI metadata and the tool's own homepage.

**Every candidate is validated.** Guessing by name alone is dangerous: a bare PyPI lookup returns `katylava/memepy` for MEME and `shyal/vulcan`, a flashcard app, for vulcan. A wrong repository link is the same class of error as a wrong DOI, so a candidate is accepted only on an exact name match or real vocabulary overlap between repository and tool.

- **130 accepted** and applied to the catalog.
- **319 held for review** below; none of these are applied.
- **943 records yielded no candidate at all** from any source. These are cached as such so the monthly refresh does not re-fetch the same third-party homepages to learn nothing new; `--refresh` reconsiders them.

## Held for review

| Tool | Candidate | Source | Why it was not accepted | Repo description |
| --- | --- | --- | --- | --- |
| 3 aQTL-atlas | [ZhengXia/DaPars](https://github.com/ZhengXia/DaPars) | homepage | no name match and only 2 shared terms (alternative, polyade… | DaPars(Dynamic analysis of Alternative PolyAdenylation from RNA-seq) |
| 3DPolyS-LE | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| ACTION | [xhjkl/action.py](https://github.com/xhjkl/action.py) | pypi | name matches but only 0 shared terms () | Command-line arguments parser |
| ADASTRA | [kyegomez/astra](https://github.com/kyegomez/astra) | pypi | no name match and only 0 shared terms () | Astra is an language/compiler designed to unleash the true power of artificial… |
| Allegro | [BioTools-Tek/packages](https://github.com/BioTools-Tek/packages) | bioconda | no name match and only 0 shared terms () | Collection of bioinformatic packages for public access |
| Alphabet | [reale/alphabet](https://github.com/reale/alphabet) | pypi | name matches but only 0 shared terms () | Uses various methods to recognize text. |
| AlphaBeta | [trevorstephens/alphabeta](https://github.com/trevorstephens/alphabeta) | pypi | name matches but only 1 shared terms (alphabeta) | A/B testing tools |
| AMARETTO | [the1bit/amaretto](https://github.com/the1bit/amaretto) | pypi | name matches but only 1 shared terms (amaretto) | AMArETTo - Azure MAnagEmenT by The1bit |
| annotatr | [rcavalcante/annotatr](https://github.com/rcavalcante/annotatr) | bioconductor | name matches but only 1 shared terms (annotatr) | Package Homepage: http://bioconductor.org/packages/devel/bioc/html/annotatr.htm… |
| APPLES | [balabanmetin/apples](https://github.com/balabanmetin/apples) | pypi | name matches but only 0 shared terms () | distance based phylogenetic placement |
| AptCompare | [dudtls22/aptCompare](https://github.com/dudtls22/aptCompare) | github-search | name matches but only 0 shared terms () | 아파트 실거래 시세 비교 웹페이지  |
| ARGO | [xinehc/argo](https://github.com/xinehc/argo) | bioconda | name matches but only 0 shared terms () | Argo: species-resolved profiling of antibiotic resistance genes in complex meta… |
| ASAP | [LeCAR-Lab/ASAP](https://github.com/LeCAR-Lab/ASAP) | github-search | name matches but only 0 shared terms () | [RSS 2025] "ASAP: Aligning Simulation and Real-World Physics for Learning Agile… |
| AUREA | [AEPAX/VerbaAurea](https://github.com/AEPAX/VerbaAurea) | github-search | no name match and only 0 shared terms () | VerbaAurea： 一个文档预处理工具，专注于为知识库构建提供高质量的文本数据。 |
| BART | [barter-rs/barter-rs](https://github.com/barter-rs/barter-rs) | github-search | no name match and only 0 shared terms () | Open-source Rust framework for building event-driven live-trading & backtesting… |
| BART Cancer | [zanglab/bart2](https://github.com/zanglab/bart2) | homepage | no name match and only 1 shared terms (bart) | bart2 package |
| BARTweb | [zanglab/bart2](https://github.com/zanglab/bart2) | homepage | no name match and only 1 shared terms (bart) | bart2 package |
| BAT | [SuperCowPowers/zat](https://github.com/SuperCowPowers/zat) | pypi | no name match and only 2 shared terms (analysis, data) | Zeek Analysis Tools (ZAT):  Processing and analysis of Zeek network data with P… |
| BayesMD | [yingboli/BayesMDL](https://github.com/yingboli/BayesMDL) | github-search | name matches but only 1 shared terms (bayesian) | A Bayesian Multiple Changepoint Detection Approach Using Minimum Description Le… |
| BayesPI | [simonsays1980/bayespin](https://github.com/simonsays1980/bayespin) | github-search | name matches but only 1 shared terms (bayesian) | An R package for Bayesian estimation of the probability of informed trading. |
| BCRANK | [bioconductor-source/BCRANK](https://github.com/bioconductor-source/BCRANK) | github-search | name matches but only 0 shared terms () |  |
| BEAT | [hvasbath/beat](https://github.com/hvasbath/beat) | pypi | name matches but only 1 shared terms (analysis) | Bayesian Earthquake Analysis Tool |
| BigMPI4py | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| BindSpace | [hy395/BindSpace](https://github.com/hy395/BindSpace) | github-search | name matches but only 1 shared terms (embedding) | TFBS models trained with HT-SELEX data using StarSpace embedding method |
| BioSwitch | [google/safevalues](https://github.com/google/safevalues) | homepage | no name match and only 2 shared terms (google, https) |  |
| BioTapestry | [BioTapestry/Production](https://github.com/BioTapestry/Production) | homepage | no name match and only 0 shared terms () | Current BioTapestry production source code release |
| BioWord | [newrelic/newrelic-browser-agent](https://github.com/newrelic/newrelic-browser-agent) | homepage | no name match and only 0 shared terms () | New Relic Browser Agent |
| Bis-SNP | [dnaase/Bis-tools](https://github.com/dnaase/Bis-tools) | bioconda | no name match and only 3 shared terms (bisulfite, methylati… | A collection of tools to deal with Bisulfite-seq/NOMe-seq (SNP/Methylation call… |
| BLSSPELLER | [drdwitte/CloudSpeller](https://github.com/drdwitte/CloudSpeller) | homepage | no name match and only 2 shared terms (comparative, discove… | Comparative motif discovery in the cloud: Hadoop implementation |
| BoBro | [Nutlope/bobrossextension](https://github.com/Nutlope/bobrossextension) | github-search | no name match and only 0 shared terms () | A Chrome extension that replaces all images on Youtube.com with pictures of Bob… |
| borealis | [yadudoc/borealis](https://github.com/yadudoc/borealis) | pypi | name matches but only 1 shared terms (borealis) | A21 Borealis  |
| BRAT | [iamsk/brat](https://github.com/iamsk/brat) | pypi | name matches but only 0 shared terms () | A framework of RESTful API based on Tornado |
| BROCKMAN | [FocusLab/brockman](https://github.com/FocusLab/brockman) | pypi | name matches but only 0 shared terms () | A Python client for working with the FocusLab API |
| BSDD | [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | pypi | no name match and only 0 shared terms () | Open source IFC library and geometry engine |
| Bubble GUM | [azuline/bubblegum](https://github.com/azuline/bubblegum) | pypi | name matches but only 0 shared terms () | deprecated; just write your own simple script; you can find my replacement in g… |
| CAGExploreR | [hkawaji/dpi1](https://github.com/hkawaji/dpi1) | homepage | no name match and only 1 shared terms (transcription) | Decomposition-based peak identification, which find peaks across a large number… |
| CaiNet | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| CanASM | [canasmh/canasmh.github.io](https://github.com/canasmh/canasmh.github.io) | github-search | repo has no description; cannot verify beyond the name |  |
| CARMEN | [mdredze/carmen-python](https://github.com/mdredze/carmen-python) | pypi | no name match and only 0 shared terms () | Geolocation for Twitter. |
| CARRIE | [mjem/carrie](https://github.com/mjem/carrie) | pypi | name matches but only 0 shared terms () | Media remote control |
| Cat-E | [usablica/intro.js](https://github.com/usablica/intro.js) | homepage | no name match and only 0 shared terms () | Lightweight, user-friendly onboarding tour library |
| CATCH | [broadinstitute/catch](https://github.com/broadinstitute/catch) | bioconda | name matches but only 0 shared terms () | A package for designing compact and comprehensive capture probe sets. |
| CEAS | [jamespeapen/ceas](https://github.com/jamespeapen/ceas) | cran | name matches but only 0 shared terms () | Cellular Energetics Analysis Software |
| CellRegulonDB | [Teichlab/cellregulondb](https://github.com/Teichlab/cellregulondb) | pypi | name matches but only 0 shared terms () | CellRegulon database code |
| cERMIT | [Cermit/DateEvent](https://github.com/Cermit/DateEvent) | github-search | no name match and only 0 shared terms () | application to show calendar events on N9/N950 eventscreen |
| CGmapTools | [wupengomics/scBS-map](https://github.com/wupengomics/scBS-map) | homepage | no name match and only 3 shared terms (bisulfite, data, seq… | Single-cell Bisulfite Sequencing Data Mapping |
| ChAMP | [wweir827/champ](https://github.com/wweir827/champ) | pypi | name matches but only 0 shared terms () |  |
| ChIC | [psaavedra/chic](https://github.com/psaavedra/chic) | pypi | name matches but only 0 shared terms () | CHecker for Items and Components |
| ChIP-GSM | [samtools/samtools](https://github.com/samtools/samtools) | homepage | no name match and only 0 shared terms () | Tools (written in C using htslib) for manipulating next-generation sequencing d… |
| ChIPComp | [EinerderIdioten/ChipCompAgent](https://github.com/EinerderIdioten/ChipCompAgent) | github-search | no name match and only 0 shared terms () | This is an AI agent to compare the baselines of different type of AI chips. It… |
| ChIPMunk | [Rigdon/chipmunk](https://github.com/Rigdon/chipmunk) | pypi | name matches but only 0 shared terms () | A very small and simple usage mechanism for Python threadlocals. |
| ChromaSig | [Dilsan15/ChromaSight](https://github.com/Dilsan15/ChromaSight) | github-search | name matches but only 0 shared terms () | A STM32 based project that assists individuals who struggle to accomplish day-t… |
| ChromHMM | [jernst98/ChromHMM](https://github.com/jernst98/ChromHMM) | bioconda | name matches but only 1 shared terms (chromhmm) |  |
| cicero | [bast/cicero](https://github.com/bast/cicero) | pypi | name matches but only 1 shared terms (cicero) | Project continues at https://tangled.org/radovan.xyz/cicero |
| CircularLogo | [biopython/biopython.github.io](https://github.com/biopython/biopython.github.io) | homepage | no name match and only 0 shared terms () | Source of biopython.org website, migrated from MediaWiki |
| CIRI | [ericb/ciri](https://github.com/ericb/ciri) | pypi | name matches but only 0 shared terms () | Python Object Serialization |
| Clarion | [chishxd/clarion](https://github.com/chishxd/clarion) | pypi | name matches but only 0 shared terms () | A lightweight, cloud-deployed web API for serving machine learning classificati… |
| CMF | [cyianor/CMF](https://github.com/cyianor/CMF) | cran | name matches but only 0 shared terms () | R package for finding a joint low-rank representation for a collection of matri… |
| cmirC | [msls-bioinfo/CmiRClustFinder_v1.0](https://github.com/msls-bioinfo/CmiRClustFinder_v1.0) | homepage | no name match and only 2 shared terms (cancer, mirna) | CmiRClustFinder v1.0: a tool for identification of CNV co-locolized miRNA, miRN… |
| cobind | [liguowang/cobind](https://github.com/liguowang/cobind) | homepage | name matches but only 1 shared terms (analysis) | collocation analysis of genomics regions |
| cobindR | [cobindr/source](https://github.com/cobindr/source) | github-search | no name match and only 0 shared terms () | source code repository of cobindR tool |
| CoBRA | [opencobra/cobrapy](https://github.com/opencobra/cobrapy) | pypi | name matches but only 1 shared terms (cobra) | COBRApy is a package for constraint-based modeling of metabolic networks. |
| Cogito | [freepik-company/fc-py-cogito](https://github.com/freepik-company/fc-py-cogito) | pypi | no name match and only 1 shared terms (cogito) |  |
| CoMeBack | [agamm/comeback](https://github.com/agamm/comeback) | pypi | name matches but only 0 shared terms () | Project restoration in one command, auto open everything! |
| ComHub | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| CPModule | [CPModule-IITG/Algomaniacs-2025](https://github.com/CPModule-IITG/Algomaniacs-2025) | github-search | no name match and only 0 shared terms () | Contains all the lectures and lecture materials of Algomaniacs 2025 |
| createcontrolsubset | [samtools/htslib](https://github.com/samtools/htslib) | homepage | no name match and only 0 shared terms () | C library for high-throughput sequencing data formats |
| CREMA | [bmcfee/crema](https://github.com/bmcfee/crema) | pypi | name matches but only 0 shared terms () | convolutional and recurrent estimators for music analysis |
| CREME | [creme-ml/creme](https://github.com/creme-ml/creme) | pypi | name matches but only 0 shared terms () | 🌊 Online machine learning in Python |
| CRISPRFinder | [hyattpd/Prodigal](https://github.com/hyattpd/Prodigal) | homepage | no name match and only 0 shared terms () | Prodigal Gene Prediction Software |
| Cropper | [astronouth7303/cropper](https://github.com/astronouth7303/cropper) | pypi | name matches but only 1 shared terms (crop) | A simple application to crop images into multiple pieces. |
| CRUNCH | [kracekumar/crunch](https://github.com/kracekumar/crunch) | pypi | name matches but only 1 shared terms (line) | Command line utitlity to download files from terminal |
| CSA | [imarkonis/csa](https://github.com/imarkonis/csa) | cran | repo has no description; cannot verify beyond the name |  |
| CSAR | [ajfriend/csar_py](https://github.com/ajfriend/csar_py) | pypi | name matches but only 0 shared terms () | Conic spherical aspect ratio: tightest enclosing cone of a point set on the uni… |
| csaw | [NicholasCullenCooper/csaw](https://github.com/NicholasCullenCooper/csaw) | pypi | name matches but only 0 shared terms () | AI config governance for every repo: mount layered agent instructions, skills,… |
| Cscan | [edoggy777/cscan](https://github.com/edoggy777/cscan) | pypi | name matches but only 0 shared terms () | command-line tool for analyzing C source code for memory safety |
| CSDeconv | [newrelic/newrelic-browser-agent](https://github.com/newrelic/newrelic-browser-agent) | homepage | no name match and only 0 shared terms () | New Relic Browser Agent |
| csRNA-seq | [annamcd511/csRNA-seq_WalkThru](https://github.com/annamcd511/csRNA-seq_WalkThru) | github-search | no name match and only 0 shared terms () |  |
| CSSQ | [Tatsh/cssq](https://github.com/Tatsh/cssq) | pypi | name matches but only 0 shared terms () | Filter HTML with a CSS query |
| CUDA-MEME | [angelfloreso/CUDA-Memetic-Algorithm](https://github.com/angelfloreso/CUDA-Memetic-Algorithm) | github-search | no name match and only 2 shared terms (algorithm, cuda) | CUDA code for DE+PSO for Gene Regulatory Network inference |
| cuffdiff | [cole-trapnell-lab/cufflinks](https://github.com/cole-trapnell-lab/cufflinks) | homepage | no name match and only 2 shared terms (expression, find) |  |
| CWAS-Plus | [sanderslab/cwas](https://github.com/sanderslab/cwas) | homepage | no name match and only 1 shared terms (category) |  |
| DamMapper | [readthedocs/sphinx_rtd_theme](https://github.com/readthedocs/sphinx_rtd_theme) | homepage | no name match and only 0 shared terms () | Sphinx theme from Read the Docs |
| DANPOS | [google/safevalues](https://github.com/google/safevalues) | homepage | no name match and only 0 shared terms () |  |
| DBChIP | [bioconductor-source/DBChIP](https://github.com/bioconductor-source/DBChIP) | github-search | name matches but only 0 shared terms () |  |
| dbGAP | [crDDI/dbgap](https://github.com/crDDI/dbgap) | pypi | name matches but only 1 shared terms (dbgap) | dbGaP to biocaddie conversion utilities |
| DBTSS | [DBKERO/genome_browser](https://github.com/DBKERO/genome_browser) | homepage | no name match and only 0 shared terms () | Simple and fast html5 canvas based genome browser |
| DECODE | [deshima-dev/decode](https://github.com/deshima-dev/decode) | pypi | name matches but only 0 shared terms () | :zap: DESHIMA code for data analysis |
| DeFCoM | [MarisaKirisame/DefComBlog](https://github.com/MarisaKirisame/DefComBlog) | github-search | no name match and only 0 shared terms () |  |
| DeFuse | [antsticky/defuse](https://github.com/antsticky/defuse) | pypi | name matches but only 0 shared terms () |  |
| DExTER | [igormagalhaesr/dexter](https://github.com/igormagalhaesr/dexter) | pypi | name matches but only 1 shared terms (analysis) | Data Exploration Terser |
| Dimont | [Jstacs/Jstacs](https://github.com/Jstacs/Jstacs) | bioconda | no name match and only 1 shared terms (data) |  |
| dipwmsearch | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| DiRE | [kyclark/dire](https://github.com/kyclark/dire) | pypi | name matches but only 0 shared terms () | Python equivalent of Perl's warn/die functions |
| DMF | [quoctoanpk2511/matching-framework](https://github.com/quoctoanpk2511/matching-framework) | pypi | no name match and only 0 shared terms () |  |
| DMFpred | [soedinglab/hh-suite](https://github.com/soedinglab/hh-suite) | homepage | no name match and only 1 shared terms (protein) | Remote protein homology detection suite. |
| ENdb | [endatabas/endb](https://github.com/endatabas/endb) | pypi | name matches but only 1 shared terms (database) | SQL document database with full history. |
| EP3 | [thespacedoctor/ep3](https://github.com/thespacedoctor/ep3) | pypi | name matches but only 0 shared terms () | Tools to help verify astronomical data meets the standards required for ESO Pha… |
| epiGeEC | [galaxyproject/galaxy-test-data](https://github.com/galaxyproject/galaxy-test-data) | homepage | no name match and only 0 shared terms () | Test data files used by Galaxy. |
| EpiSegMix | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| epiTOC2 | [zenodo/zenodo-rdm](https://github.com/zenodo/zenodo-rdm) | homepage | no name match and only 0 shared terms () | Zenodo, powered by InvenioRDM |
| EPIXplorer | [bioinfomaticsCSU/LoopPredictor](https://github.com/bioinfomaticsCSU/LoopPredictor) | homepage | no name match and only 1 shared terms (enhancer) | LoopPredictor: Predicting unknown enhancer-mediated genome topology by an ensem… |
| EPSILON | [twisted/epsilon](https://github.com/twisted/epsilon) | pypi | name matches but only 0 shared terms () | Library of utility modules, used by ex-Divmod projects |
| eQTL Catalogue | [eQTL-Catalogue/eQTL-Catalogue-resources](https://github.com/eQTL-Catalogue/eQTL-Catalogue-resources) | homepage | no name match and only 3 shared terms (catalogue, eqtl, qtl… |  |
| esATAC | [wzthu/esATAC](https://github.com/wzthu/esATAC) | bioconductor | name matches but only 0 shared terms () | Bioconductor package esATAC: an Easy-to-use Systematic pipeline for ATAC-seq da… |
| FastMap | [r-lib/fastmap](https://github.com/r-lib/fastmap) | cran | name matches but only 0 shared terms () | Fast map implementation for R |
| figeno | [CompEpigen/figeno](https://github.com/CompEpigen/figeno) | pypi | name matches but only 1 shared terms (data) | Tool for plotting sequencing data along genomic coordinates. |
| FIRE | [google/python-fire](https://github.com/google/python-fire) | pypi | no name match and only 0 shared terms () | Python Fire is a library for automatically generating command line interfaces (… |
| FIRE-pro | [yinghuocho/firefly-proxy](https://github.com/yinghuocho/firefly-proxy) | github-search | no name match and only 0 shared terms () | A proxy software to help circumventing the Great Firewall. |
| FiToM | [newrelic/newrelic-browser-agent](https://github.com/newrelic/newrelic-browser-agent) | homepage | no name match and only 0 shared terms () | New Relic Browser Agent |
| FITs | [ntessore/fits](https://github.com/ntessore/fits) | pypi | name matches but only 1 shared terms (fits) | FITS file reader for Python |
| FlexFlux | [lmarmiesse/FlexFlux](https://github.com/lmarmiesse/FlexFlux) | homepage | name matches but only 1 shared terms (metabolic) | FlexFlux is a tool for metabolic fluxes analysis. It is a java application usab… |
| FOG | [Yomguithereal/fog](https://github.com/Yomguithereal/fog) | pypi | name matches but only 0 shared terms () | A fuzzy matching & clustering library for python. |
| FORECAST | [robjhyndman/forecast](https://github.com/robjhyndman/forecast) | cran | name matches but only 0 shared terms () | Forecasting Functions for Time Series and Linear Models |
| FXR | [pmav99/fxr](https://github.com/pmav99/fxr) | pypi | name matches but only 0 shared terms () | An ag/sed replacement |
| GADEM | [jslixiaolin/GADemo](https://github.com/jslixiaolin/GADemo) | github-search | name matches but only 0 shared terms () | 经典遗传算法的Java实现以及遗传算法实现自动组卷 |
| garfield | [zhou-1314/Garfield](https://github.com/zhou-1314/Garfield) | pypi | name matches but only 1 shared terms (garfield) | Graph-based Contrastive Learning enable Fast Single-Cell Embedding |
| gCUP | [fajfer/gcups](https://github.com/fajfer/gcups) | github-search | name matches but only 0 shared terms () | Green Cell UPS software in container |
| GeneCodis | [GENyO-BioInformatics/GeneCodis](https://github.com/GENyO-BioInformatics/GeneCodis) | homepage | name matches but only 1 shared terms (genecodis) |  |
| Geneious | [SmithsonianWorkshops/GeneiousLIMS](https://github.com/SmithsonianWorkshops/GeneiousLIMS) | github-search | no name match and only 0 shared terms () | Materials for a series on how to use Geneious and its LIMS plugin to document t… |
| generegulation | [rukon-uddin/GeneRegulation](https://github.com/rukon-uddin/GeneRegulation) | github-search | name matches but only 0 shared terms () |  |
| getintrons | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | homepage | no name match and only 0 shared terms () | Weighs the soul of incoming HTTP requests to stop AI crawlers |
| GGB | [reshalfahsi/ggb](https://github.com/reshalfahsi/ggb) | pypi | name matches but only 1 shared terms (ggb) | Implementation of GGB color space |
| GGEA | [clement-alexandre/TotemBionet](https://github.com/clement-alexandre/TotemBionet) | pypi | no name match and only 0 shared terms () | Interactive Jupyter notebook for an accessible and reproducible computational a… |
| GGtools | [lcx366/GGTOOLS](https://github.com/lcx366/GGTOOLS) | pypi | name matches but only 1 shared terms (data) | The ggtools package is an archive of scientific routines that can be used to ha… |
| Gibbs Motif Sampler | [mitbal/gibbs-sampler-motif-finding](https://github.com/mitbal/gibbs-sampler-motif-finding) | github-search | no name match and only 1 shared terms (gibbs) | Gibbs sampler for finding motif in DNA sequence |
| GINsim | [GINsim/GINsim-python](https://github.com/GINsim/GINsim-python) | pypi | no name match and only 0 shared terms () | Python bindings for GINsim and bioLQM |
| GOTHiC | [be5invis/Sarasa-Gothic](https://github.com/be5invis/Sarasa-Gothic) | github-search | no name match and only 0 shared terms () | Sarasa Gothic / 更纱黑体 / 更紗黑體 / 更紗ゴシック / 사라사 고딕 |
| GPMiner | [LHanLi/GPminer](https://github.com/LHanLi/GPminer) | pypi | repo has no description; cannot verify beyond the name |  |
| GPS | [ZheyuanLi/gps](https://github.com/ZheyuanLi/gps) | cran | name matches but only 0 shared terms () | General P-Splines |
| GRaNIE | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| GRaNPA | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| GREAT | [Julian/Great](https://github.com/Julian/Great) | pypi | name matches but only 0 shared terms () | A ratings aggregator |
| GREGOR | [modelblocks-org/gregor](https://github.com/modelblocks-org/gregor) | pypi | name matches but only 0 shared terms () | Disaggregation and aggregation of spatial data |
| GReNaDIne | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| GRIT | [rsgalloway/grit](https://github.com/rsgalloway/grit) | pypi | name matches but only 0 shared terms () | Object oriented read-write access to git repos, hierarchical git repos with rem… |
| GROK | [zopefoundation/grok](https://github.com/zopefoundation/grok) | pypi | name matches but only 0 shared terms () | Grok: Now even cavemen can use Zope 3! |
| Hammock | [kadirpekel/hammock](https://github.com/kadirpekel/hammock) | pypi | name matches but only 0 shared terms () | rest like a boss |
| HemAtlas | [marcinjesien-ai/Hematlas](https://github.com/marcinjesien-ai/Hematlas) | github-search | name matches but only 0 shared terms () | Arlas |
| hfAIM | [HHenok23/hfaimages](https://github.com/HHenok23/hfaimages) | github-search | repo has no description; cannot verify beyond the name |  |
| hicrep | [dejunlin/hicrep](https://github.com/dejunlin/hicrep) | pypi | name matches but only 1 shared terms (data) | Python implementation of HiCRep stratum-adjusted correlation coefficient of Hi-… |
| hiHMM | [google/safevalues](https://github.com/google/safevalues) | homepage | no name match and only 1 shared terms (types) |  |
| HINT | [parklab/HiNT](https://github.com/parklab/HiNT) | bioconda | name matches but only 0 shared terms () | HiC for  copy Number variation and Translocation detection |
| HOCOMOCO | [autosome-ru/hocomoco_v9](https://github.com/autosome-ru/hocomoco_v9) | homepage | name matches but only 0 shared terms () | Old version of HOCOMOCO TFBS motif database, version 9: https://autosome.ru/HOC… |
| homer | [npdeloss/mepp](https://github.com/npdeloss/mepp) | homepage | no name match and only 2 shared terms (dna, motif) | Motif Enrichment Positional Profiling (MEPP) quantifies a positional profile of… |
| ICEberg | [iceberg-project/iceberg-middleware](https://github.com/iceberg-project/iceberg-middleware) | pypi | no name match and only 0 shared terms () | This repo contains the ICEBERG middleware as it is agreed by the members of the… |
| iCR | [staudtlex/icr](https://github.com/staudtlex/icr) | cran | name matches but only 0 shared terms () | Compute Krippendorff‘s intercoder reliability coefficient Alpha in R |
| INCLUSive | [numpde/inclusive](https://github.com/numpde/inclusive) | pypi | name matches but only 0 shared terms () | Python package for 'range' and 'slice' with inclusive boundary. |
| iNETgrate | [Bioconductor/BiocManager](https://github.com/Bioconductor/BiocManager) | bioconductor | no name match and only 0 shared terms () | CRAN Package For Managing Bioconductor Packages |
| INSECT | [somasays/insect](https://github.com/somasays/insect) | pypi | name matches but only 0 shared terms () |  |
| IntOMICS | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| iQTL-VC | [xliusufe/IVGC](https://github.com/xliusufe/IVGC) | homepage | no name match and only 0 shared terms () | An R package for "Integrative Analysis of Genetical Genomics Data Incorporating… |
| iSeq | [BioOmics/iSeq](https://github.com/BioOmics/iSeq) | bioconda | name matches but only 1 shared terms (data) | Download sequencing data and metadata from  GSA, SRA, ENA, and DDBJ databases.   |
| ISMA | [Mufanc/iSmartAuto](https://github.com/Mufanc/iSmartAuto) | github-search | no name match and only 0 shared terms () | ✨全新思路✨ \| iSmart 刷课工具，自动完成任务，一分钟一门课 |
| jPREdictor | [ehrlinger/JPredictor](https://github.com/ehrlinger/JPredictor) | github-search | name matches but only 0 shared terms () | Java based temporal decomposition hazards nomograms |
| LAP | [gatagat/lap](https://github.com/gatagat/lap) | pypi | name matches but only 0 shared terms () | Linear Assignment Problem solver (LAPJV/LAPMOD). |
| LBFextract | [readthedocs/sphinx_rtd_theme](https://github.com/readthedocs/sphinx_rtd_theme) | homepage | no name match and only 0 shared terms () | Sphinx theme from Read the Docs |
| LIGAP | [Sailkiki/LiGAPU](https://github.com/Sailkiki/LiGAPU) | github-search | name matches but only 0 shared terms () |  |
| LiPLike | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| MADA | [llnl/mada](https://github.com/llnl/mada) | pypi | name matches but only 1 shared terms (mada) | The Multi Agent Design Assistant (MADA) project allows users to create and link… |
| MAGA | [whtsky/maga](https://github.com/whtsky/maga) | pypi | name matches but only 0 shared terms () | Another DHT crawler written in Python using asyncio |
| Magma | [microsoft/Magma](https://github.com/microsoft/Magma) | github-search | name matches but only 0 shared terms () | [CVPR 2025] Magma: A Foundation Model for Multimodal AI Agents |
| Manhattan Harvester | [bvilhjal/ldpred](https://github.com/bvilhjal/ldpred) | homepage | no name match and only 1 shared terms (gwas) |  |
| MARGE | [suwangbio/MARGE_py3](https://github.com/suwangbio/MARGE_py3) | bioconda | name matches but only 0 shared terms () | MARGE:Model-based Analysis of Regulation of Gene Expression (for python3) |
| mariner | [EricSDavis/mariner](https://github.com/EricSDavis/mariner) | bioconductor | name matches but only 0 shared terms () | Explore the Hi-Cs |
| Match | [EducationalTestingService/match](https://github.com/EducationalTestingService/match) | pypi | name matches but only 0 shared terms () | Match tokenized words and phrases within the original, untokenized, often messy… |
| matrix-clustering | [TheLoneNut/CorrelationMatrixClustering](https://github.com/TheLoneNut/CorrelationMatrixClustering) | github-search | no name match and only 0 shared terms () | An example on how Correlation Matrix can be displayed and clustered |
| MCOT | [yaotingwangofficial/Awesome-MCoT](https://github.com/yaotingwangofficial/Awesome-MCoT) | github-search | no name match and only 1 shared terms (comprehensive) | Multimodal Chain-of-Thought Reasoning: A Comprehensive Survey |
| MDscan | [LQCT/MDScan](https://github.com/LQCT/MDScan) | pypi | name matches but only 0 shared terms () | An efficient approach to RMSD-Based HDBSCAN Clustering of long Molecular Dynami… |
| MEDUSA | [combogenomics/medusa](https://github.com/combogenomics/medusa) | bioconda | name matches but only 0 shared terms () | A draft genome scaffolder that uses multiple reference genomes in a graph-based… |
| MEME | [katylava/memepy](https://github.com/katylava/memepy) | pypi | name matches but only 0 shared terms () | Generate memes from http://memegenerator.co |
| MEME Suite | [icaoberg/docker-meme-suite](https://github.com/icaoberg/docker-meme-suite) | github-search | no name match and only 1 shared terms (discovery) | :whale: :computer: Docker recipe for meme-suite |
| meta | [guido-s/meta](https://github.com/guido-s/meta) | cran | name matches but only 1 shared terms (meta) | Official Git repository of R package meta |
| MethBase | [smithlabcode/methbase](https://github.com/smithlabcode/methbase) | homepage | name matches but only 0 shared terms () | Thousands of high-quality analyzed methylomes. |
| methodical | [lalinguette/methodical](https://github.com/lalinguette/methodical) | pypi | name matches but only 0 shared terms () | A simple tool that scans markdown pages for headlines and assembles them in a t… |
| MethylSig | [sartorlab/methylSig](https://github.com/sartorlab/methylSig) | homepage | name matches but only 0 shared terms () | R package for DNA methylation analysis |
| MICC | [micc/micc](https://github.com/micc/micc) | pypi | name matches but only 0 shared terms () | Metric in the Curve Complex |
| MICSA | [nirhasabnis/MICSAS](https://github.com/nirhasabnis/MICSAS) | github-search | name matches but only 0 shared terms () | MISIM: A Neural Code Semantics Similarity System Using the Context-Aware Semant… |
| Mirsynergy | [dclaze/mirsynergy](https://github.com/dclaze/mirsynergy) | github-search | name matches but only 0 shared terms () | an implementation of mirsynergy |
| miRvestigator | [cplaisier/miRvestigator](https://github.com/cplaisier/miRvestigator) | homepage | name matches but only 1 shared terms (identify) | Identify miRNA that binds to a PSSM motif from 3' UTR. |
| MITSU | [ARCANGEL0/Mitsu](https://github.com/ARCANGEL0/Mitsu) | pypi | name matches but only 1 shared terms (discovery) | Meet Mitsu, your chibi red-team operator. Connect your AI provider, set the sco… |
| MixChIP | [malonzm1/LuxHMM](https://github.com/malonzm1/LuxHMM) | homepage | no name match and only 2 shared terms (probabilistic, seque… |  |
| MKT | [danchev/openmarkets](https://github.com/danchev/openmarkets) | pypi | no name match and only 0 shared terms () | A Model Context Protocol (MCP) server for agentic retrieval of financial market… |
| MoAn | [NS-Sp4ce/MoAn_Honey_Pot_Urls](https://github.com/NS-Sp4ce/MoAn_Honey_Pot_Urls) | github-search | no name match and only 0 shared terms () | X安蜜罐用的一些存在JSonp劫持的API |
| MochiView | [tdseher/mochiview2gff](https://github.com/tdseher/mochiview2gff) | github-search | no name match and only 0 shared terms () | Python script to convert MochiView annotation file to GFF3 format |
| MODalyseR | [jgm/pandoc](https://github.com/jgm/pandoc) | homepage | no name match and only 0 shared terms () | Universal markup converter |
| ModuleMaster | [yurirot/ModuleMaster64](https://github.com/yurirot/ModuleMaster64) | github-search | name matches but only 0 shared terms () | All About Me!! |
| MoSDi | [MOSDIN1/MOSDIN1](https://github.com/MOSDIN1/MOSDIN1) | github-search | name matches but only 0 shared terms () | Config files for my GitHub profile. |
| MotifCatcher | [cacampbell/motifcatcher](https://github.com/cacampbell/motifcatcher) | github-search | name matches but only 1 shared terms (matlab) | Java update of old MATLAB package for motif finding in ChIP-seq datasets |
| motifRG | [RiemannGraph/MotifRGC](https://github.com/RiemannGraph/MotifRGC) | github-search | name matches but only 1 shared terms (motif) | Motif-aware Riemannian Graph Neural Network with Generative-Contrastive Learning |
| MotifScan | [shao-lab/MotifScan](https://github.com/shao-lab/MotifScan) | bioconda | name matches but only 1 shared terms (motif) |  A motif discovery tool to detect the occurrences of known motifs |
| MotIV | [motiv-labs/janus](https://github.com/motiv-labs/janus) | github-search | no name match and only 0 shared terms () | An API Gateway written in Go |
| MPRAlib | [kircherlab/MPRAlib](https://github.com/kircherlab/MPRAlib) | bioconda | name matches but only 1 shared terms (data) | Library to analyse, filter and plot MPRA count data. |
| Mulan | [Ailln/mulan](https://github.com/Ailln/mulan) | pypi | name matches but only 0 shared terms () | 📻 人类的本质之木兰诗「复读机」～ |
| MultiBind | [BecksteinLab/multibind](https://github.com/BecksteinLab/multibind) | pypi | name matches but only 0 shared terms () | A Python package for building thermodynamically consistent state graphs. |
| MuStARD | [heyman/mustard](https://github.com/heyman/mustard) | pypi | name matches but only 0 shared terms () | DIY Docker PAAS |
| Nebula | [lhe17/nebula](https://github.com/lhe17/nebula) | cran | name matches but only 0 shared terms () |  |
| Netview | [danielgiampaolo/CIS4930_Python](https://github.com/danielgiampaolo/CIS4930_Python) | pypi | no name match and only 0 shared terms () | Network_Graphs |
| NIACS | [pebrown88/pettsy](https://github.com/pebrown88/pettsy) | homepage | no name match and only 0 shared terms () | Perturbation Theory Software for Systems |
| nlmixr2 | [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) | cran | name matches but only 1 shared terms (nlmixr) | nlmixr2 |
| Non-B DB | [abcsFrederick/non-B_gfa](https://github.com/abcsFrederick/non-B_gfa) | homepage | no name match and only 3 shared terms (forming, motifs, non) | Identify non-B forming motifs |
| Novoalign | [jsquaredosquared/novocraft-sv-benchmarking](https://github.com/jsquaredosquared/novocraft-sv-benchmarking) | homepage | no name match and only 0 shared terms () | Comparing performance of SV callers when using NovoAlign vs other aligners. |
| NovoalignCS | [jsquaredosquared/novocraft-sv-benchmarking](https://github.com/jsquaredosquared/novocraft-sv-benchmarking) | homepage | no name match and only 0 shared terms () | Comparing performance of SV callers when using NovoAlign vs other aligners. |
| nucleR | [nucleosome-dynamics/nucleR](https://github.com/nucleosome-dynamics/nucleR) | github-search | name matches but only 1 shared terms (nucleosome) | R package for nucleosome positioning |
| NucPosDB | [TeifLab/ChromHL](https://github.com/TeifLab/ChromHL) | homepage | no name match and only 1 shared terms (dna) | Predicting microdomain formation in chromatin from the DNA sequence and protein… |
| ODIN | [python-odin/odin](https://github.com/python-odin/odin) | pypi | name matches but only 1 shared terms (data) | Data-structure definition/validation/traversal, mapping and serialisation toolk… |
| oPOSSUM | [jgitr/opossum](https://github.com/jgitr/opossum) | pypi | name matches but only 1 shared terms (opossum) |  |
| optimusQual | [sib-swiss/pftools3](https://github.com/sib-swiss/pftools3) | homepage | no name match and only 0 shared terms () | A  suite of tools to build and search generalized profiles |
| ORIO | [brnorris03/Orio](https://github.com/brnorris03/Orio) | pypi | name matches but only 1 shared terms (generation) | Orio is an open-source extensible framework for the definition of domain-specif… |
| oRNAment | [scravy/ornament](https://github.com/scravy/ornament) | pypi | name matches but only 0 shared terms () | Pattern Matching for Python 3.7+ in a simple, yet powerful, extensible manner. |
| P-SCAN | [brunobeltran/pscan](https://github.com/brunobeltran/pscan) | pypi | name matches but only 0 shared terms () |  |
| PANDA | [davidvi/pypanda](https://github.com/davidvi/pypanda) | homepage | name matches but only 1 shared terms (passing) | Python implementation of PANDA (Passing Attributes between Networks for Data As… |
| Parseq | [kklmn/ParSeq](https://github.com/kklmn/ParSeq) | pypi | name matches but only 0 shared terms () | Python software library for Parallel execution of Sequential data analysis. |
| PatternChrome | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| PDmethDB | [ecomfe/echarts](https://github.com/ecomfe/echarts) | homepage | no name match and only 0 shared terms () | Apache ECharts is a powerful, interactive charting and data visualization libra… |
| peakcalling_findpeaks | [samtools/htslib](https://github.com/samtools/htslib) | homepage | no name match and only 0 shared terms () | C library for high-throughput sequencing data formats |
| PERFUMES | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| PhaseTank | [QingliGuo/PhaseTank](https://github.com/QingliGuo/PhaseTank) | github-search | name matches but only 0 shared terms () | This repository mirrors  the tool (PhaseTank) I developed during my MSc |
| PINES | [jpn--/pines](https://github.com/jpn--/pines) | pypi | name matches but only 0 shared terms () | reusable code tools |
| PipMaker | [DanteAnnetta/pipmaker](https://github.com/DanteAnnetta/pipmaker) | pypi | name matches but only 0 shared terms () | A simple module to create your own modules and upload it in pip! |
| POBO | [mschubert/python-obo](https://github.com/mschubert/python-obo) | pypi | no name match and only 0 shared terms () | Python parser and network representation of Open Biological and Biomedical Onto… |
| PolyQ | [QSDAL-IITR/PolyQ](https://github.com/QSDAL-IITR/PolyQ) | pypi | name matches but only 0 shared terms () | A novel approach to simulate Quantum Circuits using Boolean Polynomials |
| PomBase Motif search | [angular/angular](https://github.com/angular/angular) | homepage | no name match and only 0 shared terms () | Deliver web apps with confidence 🚀 |
| Porpoise | [alecthomas/porpoise](https://github.com/alecthomas/porpoise) | pypi | name matches but only 0 shared terms () | Porpoise - A Redis-based analytics framework |
| PoSSuM | [brysontyrrell/Possum](https://github.com/brysontyrrell/Possum) | pypi | name matches but only 0 shared terms () | A packaging tool for Python based AWS serverless applications. |
| Possum | [brysontyrrell/Possum](https://github.com/brysontyrrell/Possum) | pypi | name matches but only 0 shared terms () | A packaging tool for Python based AWS serverless applications. |
| POXO | [sashakile/poco](https://github.com/sashakile/poco) | pypi | no name match and only 0 shared terms () | Small and lazy panda |
| PPD | [mikiTesf/ppd](https://github.com/mikiTesf/ppd) | pypi | name matches but only 0 shared terms () | Download any periodic JW publication (g, wp, w, mwb) in any format from the com… |
| PPGR | [PolarPayne/ppgr](https://github.com/PolarPayne/ppgr) | pypi | name matches but only 0 shared terms () | Python Piped GRapher |
| Precise | [microprediction/precise](https://github.com/microprediction/precise) | pypi | name matches but only 0 shared terms () | Online Covariance and Correlation Estimation |
| PREDICT | [Svdvoort/PREDICTFastr](https://github.com/Svdvoort/PREDICTFastr) | pypi | no name match and only 1 shared terms (predict) |  |
| PRIORITY | [python-hyper/priority](https://github.com/python-hyper/priority) | pypi | name matches but only 1 shared terms (priority) | A pure-Python implementation of the HTTP/2 priority tree. |
| profileScoreDist | [bioc/profileScoreDist](https://github.com/bioc/profileScoreDist) | github-search | name matches but only 0 shared terms () | This is a read-only mirror of the git repos at https://bioconductor.org |
| PROM | [Jaymon/prom](https://github.com/Jaymon/prom) | pypi | name matches but only 0 shared terms () | A PostgreSQL or SQLite orm for Python |
| Promoter | [halirutan/IntelliJ-Key-Promoter-X](https://github.com/halirutan/IntelliJ-Key-Promoter-X) | github-search | no name match and only 0 shared terms () | Modern IntelliJ plugin to learn shortcuts for buttons |
| Protomata | [Klahadore/protomata](https://github.com/Klahadore/protomata) | github-search | name matches but only 1 shared terms (protein) | experiments towards self-organizing differentiable system for protein folding a… |
| PRP | [brettatoms/prp](https://github.com/brettatoms/prp) | pypi | name matches but only 1 shared terms (prp) |  |
| PWMEnrich | [bioconductor-source/PWMEnrich](https://github.com/bioconductor-source/PWMEnrich) | github-search | name matches but only 0 shared terms () |  |
| PWMScan | [mbreese/pwmscan](https://github.com/mbreese/pwmscan) | pypi | name matches but only 0 shared terms () |  |
| qsea | [lbiryukov/qsea](https://github.com/lbiryukov/qsea) | pypi | name matches but only 0 shared terms () | Working with Qlik Sense Engine API in a pythonic way |
| QSeq | [newrelic/newrelic-browser-agent](https://github.com/newrelic/newrelic-browser-agent) | homepage | no name match and only 0 shared terms () | New Relic Browser Agent |
| QUMA | [ebenefuenf/quma](https://github.com/ebenefuenf/quma) | pypi | name matches but only 1 shared terms (quma) | quma - A Python database libary |
| racoon_clip | [readthedocs/sphinx_rtd_theme](https://github.com/readthedocs/sphinx_rtd_theme) | homepage | no name match and only 0 shared terms () | Sphinx theme from Read the Docs |
| RANDOMIZE | [nloadholtes/nose-randomize](https://github.com/nloadholtes/nose-randomize) | pypi | no name match and only 1 shared terms (randomize) | A plugin to allow nose to run tests in a random order |
| REACTR | [natlee-the-anteel/reactrv1.0](https://github.com/natlee-the-anteel/reactrv1.0) | homepage | name matches but only 0 shared terms () | reactrv1.0 is a modular bioinformatics pipeline that automates exploration and… |
| ReadOut | [lainproliant/readout](https://github.com/lainproliant/readout) | pypi | name matches but only 0 shared terms () | A framework for detecting changes and reacting to them. |
| RECON | [Dfam-consortium/RepeatModeler](https://github.com/Dfam-consortium/RepeatModeler) | bioconda | no name match and only 0 shared terms () | De-Novo Repeat Discovery Tool |
| REDUCE | [rlabduke/reduce](https://github.com/rlabduke/reduce) | bioconda | name matches but only 0 shared terms () | Reduce - tool for adding and correcting hydrogens in PDB files |
| regCNN | [shinjan025/Pressure_predictor_ReGCNN_Drivernet](https://github.com/shinjan025/Pressure_predictor_ReGCNN_Drivernet) | github-search | no name match and only 0 shared terms () | Modify the ReGCNN from the original authors of Drivernet, to predict pressure d… |
| Regulus | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| ReMap | [jadonwagstaff/remap](https://github.com/jadonwagstaff/remap) | cran | name matches but only 0 shared terms () | R package for creating separate regional spatial models with continuous borders. |
| ReMap | [jadonwagstaff/remap](https://github.com/jadonwagstaff/remap) | cran | name matches but only 0 shared terms () | R package for creating separate regional spatial models with continuous borders. |
| RENCO | [graik/biskit](https://github.com/graik/biskit) | homepage | no name match and only 0 shared terms () | A Python platform for Structural Bioinformatics  |
| REPIC | [ccameron/REPIC](https://github.com/ccameron/REPIC) | bioconda | name matches but only 1 shared terms (repic) | REliable PIcking by Consensus (REPIC) - an ensemble learning methodology for cr… |
| Repitools | [clark-lab-robot/Repitools-git](https://github.com/clark-lab-robot/Repitools-git) | github-search | name matches but only 0 shared terms () | A git version of our Repitools R package (the R-forge svn version will *always*… |
| rGADEM | [kyoji2/RGADemo](https://github.com/kyoji2/RGADemo) | github-search | name matches but only 0 shared terms () | A sample project for RobotGaiaAnt |
| RIPSeeker | [yueli-compbio/RIPSeeker](https://github.com/yueli-compbio/RIPSeeker) | github-search | name matches but only 0 shared terms () |  |
| RNA-targeting | [ArcInstitute/RNAtargeting_web_custom](https://github.com/ArcInstitute/RNAtargeting_web_custom) | homepage | no name match and only 2 shared terms (custom, guide) | source code of the custom page for the RNA targeting website - Cas13d guide des… |
| RPMCMC | [jbriddy/rpmcmc](https://github.com/jbriddy/rpmcmc) | github-search | name matches but only 0 shared terms () |  |
| RsHSF | [americancrypto177-debug/rshsf](https://github.com/americancrypto177-debug/rshsf) | github-search | name matches but only 0 shared terms () |  |
| S-MART | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | homepage | no name match and only 0 shared terms () | Weighs the soul of incoming HTTP requests to stop AI crawlers |
| SALAD | [wieden-kennedy/salad](https://github.com/wieden-kennedy/salad) | pypi | name matches but only 0 shared terms () | Salad has moved!  |
| SBSA | [google/safevalues](https://github.com/google/safevalues) | homepage | no name match and only 0 shared terms () |  |
| scATAC-seq | [ENCODE-DCC/atac-seq-pipeline](https://github.com/ENCODE-DCC/atac-seq-pipeline) | homepage | no name match and only 2 shared terms (atac, seq) | ENCODE ATAC-seq pipeline |
| SCENIC | [BerkeleyLearnVerify/Scenic](https://github.com/BerkeleyLearnVerify/Scenic) | pypi | name matches but only 0 shared terms () |  A compiler and scenario generator for the Scenic scenario description language. |
| SCOPE | [danijar/scope](https://github.com/danijar/scope) | pypi | name matches but only 0 shared terms () | Scalable metrics logging and analysis |
| SCRAT | [javiber/scrat](https://github.com/javiber/scrat) | pypi | name matches but only 0 shared terms () | Persistent Caching of Expensive Function Results |
| SDDA | [Dingkun0817/SDDA](https://github.com/Dingkun0817/SDDA) | github-search | name matches but only 0 shared terms () | This repository contains the original Python code for "Spatial Distillation-bas… |
| SEA | [shanbay/sea](https://github.com/shanbay/sea) | pypi | name matches but only 0 shared terms () | rpc framework built on grpc |
| SELEX | [ren-lab/snp-selex](https://github.com/ren-lab/snp-selex) | github-search | name matches but only 2 shared terms (data, selex) |  |
| SemanticCS | [feature-flow-io/semanticcss](https://github.com/feature-flow-io/semanticcss) | github-search | name matches but only 0 shared terms () |  |
| SEME | [missing-semester-cn/missing-semester-cn.github.io](https://github.com/missing-semester-cn/missing-semester-cn.github.io) | github-search | no name match and only 0 shared terms () | the CS missing semester Chinese version |
| SeqBox | [iOLIGO/SeqBox](https://github.com/iOLIGO/SeqBox) | pypi | name matches but only 0 shared terms () | seq process tools box |
| seqMINER | [zhanxw/seqminer](https://github.com/zhanxw/seqminer) | cran | name matches but only 1 shared terms (data) | Query sequence data (VCF/BCF1/BCF2, Tabix, BGEN, PLINK) in R |
| SEQSIM | [tresoldi/seqsim](https://github.com/tresoldi/seqsim) | pypi | name matches but only 1 shared terms (sequence) | Python package for calculating sequence similarity (especially string similarit… |
| SHARK.capture | [whatwg/fetch](https://github.com/whatwg/fetch) | homepage | no name match and only 0 shared terms () | Fetch Standard |
| Sherman | [pypa/sampleproject](https://github.com/pypa/sampleproject) | pypi | no name match and only 0 shared terms () | A sample project that exists for PyPUG's "Tutorial on Packaging and Distributin… |
| SIMD | [jweinst1/pysimd](https://github.com/jweinst1/pysimd) | pypi | name matches but only 0 shared terms () | A Python SIMD C-Extension Module |
| SiTaR | [statist7/sitar](https://github.com/statist7/sitar) | cran | name matches but only 0 shared terms () | Growth curve analysis |
| SMARTIV | [babel/babel](https://github.com/babel/babel) | homepage | no name match and only 0 shared terms () | 🐠 Babel is a compiler for writing next generation JavaScript. |
| Snapper | [DNKonanov/snapper-man-test](https://github.com/DNKonanov/snapper-man-test) | homepage | no name match and only 0 shared terms () | Readthedocs manual for Snapper |
| Snowprint-UI | [simonsnitz/snowprint-ui](https://github.com/simonsnitz/snowprint-ui) | github-search | name matches but only 1 shared terms (snowprint) |  |
| SOCS | [simonsobs/ocs](https://github.com/simonsobs/ocs) | pypi | no name match and only 0 shared terms () | A distributed control system for astronomical observatories. |
| SPONGE | [IamBusy/sponge](https://github.com/IamBusy/sponge) | pypi | name matches but only 0 shared terms () | An elegant  cache library for python  一个高性能优雅的缓存库 |
| SPP | [hit9/spp_py](https://github.com/hit9/spp_py) | pypi | name matches but only 0 shared terms () | SSDB Protocol Parser For Python, Built For Speed. |
| SQTL | [newrelic/newrelic-browser-agent](https://github.com/newrelic/newrelic-browser-agent) | homepage | no name match and only 0 shared terms () | New Relic Browser Agent |
| SSA | [yannikschaelte/ssa](https://github.com/yannikschaelte/ssa) | pypi | name matches but only 0 shared terms () | Stochastic Simulation Algorithms. |
| SteinerNet | [afshinsadeghi/steinernetpy](https://github.com/afshinsadeghi/steinernetpy) | pypi | name matches but only 0 shared terms () | Python library implementing Steiner tree algorithms  |
| STREAM | [pinellolab/STREAM](https://github.com/pinellolab/STREAM) | bioconda | name matches but only 0 shared terms () | STREAM: Single-cell Trajectories Reconstruction, Exploration And Mapping of sin… |
| STREME | [streme-fun/streme-frontend](https://github.com/streme-fun/streme-frontend) | github-search | no name match and only 1 shared terms (streme) |  |
| Swan | [SwanHubX/SwanLab](https://github.com/SwanHubX/SwanLab) | github-search | name matches but only 1 shared terms (model) | ⚡️SwanLab - an open-source, modern-design AI training tracking and visualizatio… |
| SwissRegulon | [jmbreda/Sanity](https://github.com/jmbreda/Sanity) | homepage | no name match and only 0 shared terms () | Filtering of Poison noise on a single-cell RNA-seq UMI count matrix |
| T-Gene | [huggingface/text-generation-inference](https://github.com/huggingface/text-generation-inference) | github-search | no name match and only 0 shared terms () | Large Language Model Text Generation Inference |
| T-WEoN | [networkbiolab/WEoN](https://github.com/networkbiolab/WEoN) | homepage | no name match and only 2 shared terms (networks, weighted) | Inference method for Weighted Epigenomics Networks |
| TACT | [jonchang/tact](https://github.com/jonchang/tact) | pypi | name matches but only 0 shared terms () | Taxonomy addition for complete trees |
| TEISER | [beyond-all-reason/teiserver](https://github.com/beyond-all-reason/teiserver) | github-search | name matches but only 0 shared terms () | Middleware server for online gaming |
| TF2Network | [jack-avery/ansible-tf2network](https://github.com/jack-avery/ansible-tf2network) | github-search | no name match and only 0 shared terms () | Ansible playbook for Team Fortress 2 server cluster |
| TFmotifView | [steinmann/peakzilla](https://github.com/steinmann/peakzilla) | homepage | no name match and only 2 shared terms (factor, transcriptio… | Peakzilla is a self-learning algorithm to identify transcription factor binding… |
| TFPred | [vivekka93/tfpred](https://github.com/vivekka93/tfpred) | pypi | name matches but only 0 shared terms () | Use tensorflow model to run predictions with resource constraints |
| tfscan | [wils0ns/tfscan](https://github.com/wils0ns/tfscan) | github-search | name matches but only 0 shared terms () | Inspect Terraform resources in a state and plan JSON files |
| TFutils | [tfutils/tfenv](https://github.com/tfutils/tfenv) | github-search | no name match and only 0 shared terms () | Terraform version manager |
| TimeNexus | [cytoscape/cytoscape](https://github.com/cytoscape/cytoscape) | homepage | no name match and only 1 shared terms (cytoscape) | Cytoscape: an open source platform for network analysis and visualization |
| TIPR | [r-causal/tipr](https://github.com/r-causal/tipr) | cran | name matches but only 0 shared terms () | An R package for conducting sensitivity analyses for unmeasured confounders |
| TMB | [bioinfo-pf-curie/TMB](https://github.com/bioinfo-pf-curie/TMB) | bioconda | name matches but only 0 shared terms () | Tumor Mutational Burden |
| ToPP | [proffitteoy/Topp](https://github.com/proffitteoy/Topp) | pypi | name matches but only 1 shared terms (analysis) |  |
| triform | [dame-cell/Triformer](https://github.com/dame-cell/Triformer) | github-search | name matches but only 0 shared terms () | Transformers components but in Triton  |
| TripLexicon | [SchulzLab/TriplexAligner](https://github.com/SchulzLab/TriplexAligner) | homepage | no name match and only 2 shared terms (dna, rna) | A method for sequence based prediction of RNA-DNA triplices. |
| TRlnc | [netarch001039/trlncs](https://github.com/netarch001039/trlncs) | github-search | name matches but only 0 shared terms () |  |
| TSSFinder | [tssfinder/tssfinder.github.io](https://github.com/tssfinder/tssfinder.github.io) | homepage | no name match and only 2 shared terms (prediction, tssfinde… |  |
| UROPA | [loosolab/UROPA](https://github.com/loosolab/UROPA) | bioconda | name matches but only 1 shared terms (universal) | Universal RObust Peak Annotator |
| VariantTools | [vatlab/varianttools](https://github.com/vatlab/varianttools) | github-search | name matches but only 1 shared terms (variants) | software tool for the manipulation, annotation, selection, and analysis of vari… |
| VISDB | [chhankyao/visdb](https://github.com/chhankyao/visdb) | github-search | name matches but only 2 shared terms (human, visdb) |  |
| VISION | [guanjue/IDEAS_2018](https://github.com/guanjue/IDEAS_2018) | homepage | no name match and only 0 shared terms () | Jointly characterizing epigenetic dynamics across multiple cell types |
| WashU Epigenome Browser | [twlab/eg3](https://github.com/twlab/eg3) | homepage | no name match and only 3 shared terms (browser, epigenome,… | WashU Epigenome Browser (3rd generation, since 2025) |
| WaveSeqR | [rdrr-io/rdrr-issues](https://github.com/rdrr-io/rdrr-issues) | homepage | no name match and only 0 shared terms () | rdrr.io issues |
| WebLogo 3 | [WebLogo/weblogo](https://github.com/WebLogo/weblogo) | homepage | no name match and only 2 shared terms (logos, sequence) | WebLogo 3: Sequence Logos redrawn |
| Weeder | [GambitResearch/weeder](https://github.com/GambitResearch/weeder) | pypi | name matches but only 0 shared terms () | Remove unneeded historical files |
| X2K Web | [MaayanLab/x2k_web](https://github.com/MaayanLab/x2k_web) | homepage | name matches but only 0 shared terms () | The X2K Web project |
| YAPP | [hathora/yapp-sdk](https://github.com/hathora/yapp-sdk) | pypi | name matches but only 0 shared terms () |  |
