# Category audit

875 rows display categories the LLM pass assigned; 1997 (tool, category) pairs were judged.

- **144** assigned categories every sample from both families rejected.
- **24** categories the pass discarded that both families restore.
- A row left with nothing falls back to the rule-derived set.

| tool | removed | restored |
| --- | --- | --- |
| 3DGene | tfbs-prediction, peak-calling | - |
| 3DIV | chip-resources, nucleosome-chromatin | - |
| AgingReG | chip-resources, grn-inference | - |
| Akita Semifreddo | tfbs-prediction, regulatory-variants | - |
| ATACAmp | peak-calling | - |
| BIRD | - | regulatory-variants |
| BSGatlas | tfbs-prediction | - |
| CamRegBase | tfbs-prediction | - |
| capC-MAP | peak-calling | - |
| CARNIVAL | tfbs-prediction | - |
| CATCH | peak-calling | - |
| CCSeq | tfbs-prediction, peak-calling | - |
| ChiCMaxima | tfbs-prediction, peak-calling | - |
| CHIPIN | chip-resources | - |
| ChIPSeqSpike | peak-calling | - |
| ChIPWig | peak-calling | - |
| ChIPXpress | chip-resources | - |
| chromswitch | peak-annotation | nucleosome-chromatin |
| cicero | - | nucleosome-chromatin |
| ClinTAD | tfbs-prediction | - |
| cobind | peak-calling | - |
| CRISPRepi | peak-calling, chip-resources | - |
| Cscan | - | histone-marks |
| decorate | peak-calling | - |
| deepC | regulatory-elements | - |
| DeepGMAP | grn-inference, regulatory-variants | - |
| DeepLUCIA | grn-inference | - |
| DeepTools | peak-calling | - |
| DeepVISP | motif-discovery | - |
| EpiCompare | peak-calling, peak-annotation, chip-resources | - |
| epiregulon | - | single-cell |
| epiregulon.extra | - | single-cell |
| epistack | peak-annotation, nucleosome-chromatin, histone-marks, dna-methylation, comparative | - |
| Eucalyptus Multi-omics Database (EucaMOD) | tfbs-prediction, regulatory-variants | - |
| fcScan | tfbs-prediction, regulatory-variants | - |
| figeno | peak-calling, nucleosome-chromatin | - |
| FunChIP | peak-calling, peak-annotation | - |
| GATE | regulatory-elements, histone-marks | - |
| geneAttribution | regulatory-variants | - |
| GeneCodis | tfbs-prediction, regulatory-elements, nucleosome-chromatin | - |
| GENOVA | tfbs-prediction, peak-calling | - |
| GOTHiC | tfbs-prediction, regulatory-elements | - |
| Gramene database | molecular-qtl | - |
| GRaNIE | - | chromatin-3d, single-cell |
| graphsim | grn-inference, nucleosome-chromatin | - |
| GRiNCH | peak-calling | - |
| HHMD | - | nucleosome-chromatin |
| Hi-Compass | - | nucleosome-chromatin |
| hiHMM | - | nucleosome-chromatin |
| ICN | grn-inference, nucleosome-chromatin | - |
| iMARGI | tfbs-prediction | - |
| ISON (Integrated Spatial Omics Network) | - | nucleosome-chromatin, single-cell |
| Lambda3 | dna-methylation | - |
| LBFextract | tfbs-prediction | - |
| LEPAE | regulatory-variants | tfbs-prediction |
| LimeNex | grn-inference | - |
| linkSet | regulatory-elements | - |
| LncSEA | regulatory-elements | - |
| LOLAweb | tfbs-prediction | - |
| Loop Catalog | - | chip-resources |
| MADAP | peak-annotation | - |
| magrene | grn-inference | - |
| MAnorm_2 | peak-calling, peak-annotation | - |
| MAPS | peak-calling | - |
| MCLand | grn-inference, nucleosome-chromatin | - |
| META-BASE | chip-resources, nucleosome-chromatin | - |
| monaLisa | motif-discovery, motif-comparison | - |
| Motto | motif-discovery, motif-comparison | - |
| mutalisk | regulatory-variants | - |
| NarrowPeaks | peak-calling | - |
| NsRRR | grn-inference | - |
| nucleR | peak-annotation | nucleosome-chromatin |
| OneSC | tfbs-prediction | - |
| Open Targets Genetics | regulatory-variants | - |
| Peakachu | peak-calling | - |
| PhaeoEpiView | regulatory-elements, peak-calling | - |
| phantompeakqualtools | peak-calling, chip-resources | - |
| PheLiGe | regulatory-variants, molecular-qtl | - |
| PIRCh-seq | peak-calling | - |
| PlantTFcat | motif-databases | - |
| plot2DO | peak-annotation | - |
| profileplyr | peak-annotation | - |
| pyLocusZoom | regulatory-variants, molecular-qtl | - |
| QuasR | peak-calling, chip-resources | - |
| R3CPET | peak-calling | - |
| Regeneration Roadmap | motif-databases, tfbs-prediction, chip-resources, nucleosome-chromatin, single-cell | - |
| RELICS | tfbs-prediction | - |
| RHPCG | regulatory-elements, grn-inference | - |
| RSAT retrieve-ensembl-seq | tfbs-prediction | - |
| Rsubread | peak-calling | - |
| scBOND: Bidirectional Multiomic Translation | - | dna-methylation |
| scMultiSim | grn-inference | nucleosome-chromatin |
| ScriptManager | peak-calling, peak-annotation, chip-resources, single-cell | - |
| segmenter | - | nucleosome-chromatin |
| Selfish | - | nucleosome-chromatin |
| seqsetvis | peak-annotation, chip-resources | - |
| SexAnnoDB | regulatory-variants | - |
| SimSearch | tfbs-prediction, nucleosome-chromatin | - |
| SnapHiC | peak-calling, nucleosome-chromatin | - |
| SraTailor | peak-annotation, chip-resources | - |
| STED: Single-cell Topic modeling and Epigenetic deconvolution | peak-calling | - |
| Structural Genomics of Histone Tail Recognition | histone-marks | - |
| systemPipeR | peak-calling, peak-annotation, chip-resources | - |
| TAPIOCA | - | nucleosome-chromatin |
| TCseq | peak-calling, nucleosome-chromatin | - |
| TENET | regulatory-variants | regulatory-elements |
| TFBSFootprinter | - | motif-scanning, regulatory-elements |
| THInCR | regulatory-elements | - |
| TransView | peak-calling | - |
| VEPAD | regulatory-variants | - |
