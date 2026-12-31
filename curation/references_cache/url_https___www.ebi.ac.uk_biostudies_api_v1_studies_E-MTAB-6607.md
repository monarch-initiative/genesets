---
reference_id: url:https://www.ebi.ac.uk/biostudies/api/v1/studies/E-MTAB-6607
extractor_version: 1
url_source_version: 2
title: "https://www.ebi.ac.uk/biostudies/api/v1/studies/E-MTAB-6607"
content_type: url
---

# https://www.ebi.ac.uk/biostudies/api/v1/studies/E-MTAB-6607

## Content

{
  "accno" : "E-MTAB-6607",
  "attributes" : [ {
    "name" : "Title",
    "value" : "RNA-seq of PBMC derived macrophages derived from healthy donors in response to lipid A or TNF alpha (Dataset_170630_SysmedIBD_RNA_HEngland)"
  }, {
    "name" : "ReleaseDate",
    "value" : "2022-09-30"
  }, {
    "name" : "RootPath",
    "value" : "E-MTAB-6607"
  }, {
    "name" : "AttachTo",
    "value" : "ArrayExpress"
  } ],
  "section" : {
    "accno" : "s-E-MTAB-6607",
    "type" : "Study",
    "attributes" : [ {
      "name" : "Title",
      "value" : "RNA-seq of PBMC derived macrophages derived from healthy donors in response to lipid A or TNF alpha (Dataset_170630_SysmedIBD_RNA_HEngland)"
    }, {
      "name" : "Study type",
      "value" : "RNA-seq of coding RNA",
      "valqual" : [ {
        "name" : "Ontology",
        "value" : "EFO"
      }, {
        "name" : "TermId",
        "value" : "EFO_0003738"
      } ]
    }, {
      "name" : "Organism",
      "value" : "Homo sapiens"
    }, {
      "name" : "Description",
      "value" : "This aim of this study is to understand changes in gene expression in PBMC-derived macrophages (from healthy individuals) in response to lipid A or TNF alpha stimulation"
    } ],
    "links" : [ [ {
      "url" : "ERP107638",
      "attributes" : [ {
        "name" : "Type",
        "value" : "ENA"
      } ]
    } ] ],
    "subsections" : [ [ {
      "accno" : "P-MTAB-73211",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73211"
      }, {
        "name" : "Type",
        "value" : "sample collection protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0005518"
        } ]
      }, {
        "name" : "Description",
        "value" : "Blood samples were collected from 3 healthy volunteers and peripheral blood mononuclear cells (PBMCs) isolated by density gradient centrifugation on Ficoll. PBMCs were differentiated into macrophages using macrophage colony-stimulating factor (M-CSF). Cells were stimulated for 3h as detailed and total RNA extracted."
      } ]
    }, {
      "accno" : "P-MTAB-73218",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73218"
      }, {
        "name" : "Type",
        "value" : "high throughput sequence alignment protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0004917"
        } ]
      }, {
        "name" : "Description",
        "value" : "Read alignment was performed using STAR aligner software (STAR-2.5.2a) with default settings. \\\\\"STAR --readFilesCommand zcat --runThreadN 16  --genomeDir Mus_musculus.GRCm38.84  --readFilesIn \\\\\"mySample_R1.fastq.gz\\\\\"  \\\\\"mySample_R2.fastq.gz\\\\\"  --outFileNamePrefix mySample  --outSAMtype BAM SortedByCoordinate\\\\\". To count reads, the htseq-count tool was used. \\\\\"htseq-count -f bam -s reverse -i gene_id -m intersection-nonempty mySample.bam Mus_musculus.GRCm38.84.gtf > mySampleCounts\\\\\"."
      }, {
        "name" : "Hardware",
        "value" : "MacBook"
      }, {
        "name" : "Software",
        "value" : "STAR, htseq-count"
      } ]
    }, {
      "accno" : "P-MTAB-73216",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73216"
      }, {
        "name" : "Type",
        "value" : "treatment protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0003969"
        } ]
      }, {
        "name" : "Description",
        "value" : "PBMC-derived macrophages were stimulated with either media alone, 200ng/ml lipid A or 50ng/ml TNF alpha for 3h before RNA isolation. ~2x10^6 cells were stimulated per condition."
      } ]
    }, {
      "accno" : "P-MTAB-73217",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73217"
      }, {
        "name" : "Type",
        "value" : "normalization data transformation protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0003816"
        } ]
      }, {
        "name" : "Description",
        "value" : "For the processing of the data, such as data normalization and differential expression analysis, DESeq2 package in R was used."
      }, {
        "name" : "Software",
        "value" : "DESeq2 R package"
      } ]
    }, {
      "accno" : "P-MTAB-73214",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73214"
      }, {
        "name" : "Type",
        "value" : "nucleic acid sequencing protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0004170"
        } ]
      }, {
        "name" : "Description",
        "value" : "Libraries were sequenced on an Illumina HiSeq 2500 with 2x 125 bp paired end reads and 9 samples / lane."
      }, {
        "name" : "Hardware",
        "value" : "Illumina HiSeq 2000"
      } ]
    }, {
      "accno" : "P-MTAB-73215",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73215"
      }, {
        "name" : "Type",
        "value" : "growth protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0003789"
        } ]
      }, {
        "name" : "Description",
        "value" : "PBMCs were differentiated to macrophages in RPMI + 10% FCS with 50ng/ml M-CSF for 8 days before stimulation."
      } ]
    }, {
      "accno" : "P-MTAB-73212",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73212"
      }, {
        "name" : "Type",
        "value" : "nucleic acid extraction protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0002944"
        } ]
      }, {
        "name" : "Description",
        "value" : "RNA was extracted using the mirVana RNA isolation kit according to the manufacturer's instructions. Input RNA quality was assessed on a TapeStation2200 using the RNA Screen Tape to confirm high RNA quality  (RIN score > 8) according to manufacturers instructions."
      } ]
    }, {
      "accno" : "P-MTAB-73213",
      "type" : "Protocols",
      "attributes" : [ {
        "name" : "Name",
        "value" : "P-MTAB-73213"
      }, {
        "name" : "Type",
        "value" : "nucleic acid library construction protocol",
        "valqual" : [ {
          "name" : "Ontology",
          "value" : "EFO"
        }, {
          "name" : "TermId",
          "value" : "EFO_0004184"
        } ]
      }, {
        "name" : "Description",
        "value" : "Input RNA quantity was assessed using a Qubit 2.0 Fluorometer and the Qubit RNA BR Assay Kit according to manufacturers instructions. Library was constructed using the Illumina TruSeq stranded total RNA kit according to manufacturers instructions with an input of 500 ng total RNA / sample. This kit includes ribosomal RNA removal by Ribozero treatment. The quality of final libraries was checked on a TapeStation2200 using the D1000 Screen Tape."
      } ]
    } ], {
      "type" : "Author",
      "attributes" : [ {
        "name" : "Name",
        "value" : "Mohammad Tauqeer Alam"
      }, {
        "name" : "Email",
        "value" : "mdtauqeer@gmail.com"
      }, {
        "name" : "Role",
        "value" : "submitter"
      }, {
        "name" : "affiliation",
        "value" : "o1",
        "reference" : true
      } ]
    }, {
      "accno" : "o1",
      "type" : "Organization",
      "attributes" : [ {
        "name" : "Name",
        "value" : "Warwick Medical School, University of Warwick, UK"
      }, {
        "name" : "Address",
        "value" : "Warwick Medical School, University of Warwick, UK"
      } ]
    }, {
      "accno" : "s-samples-factors-E-MTAB-6607",
      "type" : "Samples",
      "attributes" : [ {
        "name" : "Sample count",
        "value" : "9"
      }, {
        "name" : "Experimental Factors",
        "value" : "stimulus",
        "valqual" : [ {
          "name" : "TermName",
          "value" : "stimulus"
        } ]
      }, {
        "name" : "Experimental Factors",
        "value" : "compound",
        "valqual" : [ {
          "name" : "TermName",
          "value" : "compound"
        } ]
      }, {
        "name" : "Experimental Factors",
        "value" : "dose",
        "valqual" : [ {
          "name" : "TermName",
          "value" : "dose"
        } ]
      } ],
      "subsections" : [ {
        "accno" : "exp_factor-E-MTAB-6607",
        "type" : "Experimental Factors",
        "attributes" : [ {
          "name" : "Dose",
          "value" : "200"
        }, {
          "name" : "Stimulus",
          "value" : "none"
        }, {
          "name" : "Stimulus",
          "value" : "tumor necrosis factor-alpha; 50 nanogram per milliliter"
        }, {
          "name" : "Compound",
          "value" : "lipid A"
        }, {
          "name" : "Compound",
          "value" : "none"
        } ],
        "subsections" : [ [ {
          "accno" : "factors_0",
          "type" : "Factors Table",
          "attributes" : [ {
            "name" : "stimulus",
            "value" : "none"
          }, {
            "name" : "compound",
            "value" : "lipid A"
          }, {
            "name" : "No. of Samples",
            "value" : "3",
            "valqual" : [ {
              "name" : "url",
              "value" : "https://www.ebi.ac.uk/ena/browser/view/ERS2318670-ERS2318672"
            } ]
          } ]
        }, {
          "accno" : "factors_1",
          "type" : "Factors Table",
          "attributes" : [ {
            "name" : "stimulus",
            "value" : "tumor necrosis factor-alpha; 50 nanogram per milliliter"
          }, {
            "name" : "compound",
            "value" : "none"
          }, {
            "name" : "No. of Samples",
            "value" : "3",
            "valqual" : [ {
              "name" : "url",
              "value" : "https://www.ebi.ac.uk/ena/browser/view/ERS2318673-ERS2318675"
            } ]
          } ]
        }, {
          "accno" : "factors_2",
          "type" : "Factors Table",
          "attributes" : [ {
            "name" : "stimulus",
            "value" : "none"
          }, {
            "name" : "compound",
            "value" : "none"
          }, {
            "name" : "No. of Samples",
            "value" : "3",
            "valqual" : [ {
              "name" : "url",
              "value" : "https://www.ebi.ac.uk/ena/browser/view/ERS2318676-ERS2318678"
            } ]
          } ]
        } ] ]
      }, {
        "accno" : "source_chars-E-MTAB-6607",
        "type" : "Source Characteristics",
        "attributes" : [ {
          "name" : "Organism",
          "value" : "Homo sapiens"
        }, {
          "name" : "Developmental stage",
          "value" : "adult"
        }, {
          "name" : "Organism part",
          "value" : "blood"
        }, {
          "name" : "Progenitor cell type",
          "value" : "peripheral blood mononuclear cell"
        }, {
          "name" : "Cell type",
          "value" : "macrophage"
        }, {
          "name" : "Individual",
          "value" : "1"
        }, {
          "name" : "Individual",
          "value" : "3"
        }, {
          "name" : "Individual",
          "value" : "2"
        } ],
        "subsections" : [ [ {
          "accno" : "source_0",
          "type" : "Characteristics Table",
          "attributes" : [ {
            "name" : "individual",
            "value" : "1"
          }, {
            "name" : "No. of Samples",
            "value" : "3",
            "valqual" : [ {
              "name" : "url",
              "value" : "https://www.ebi.ac.uk/ena/browser/view/ERS2318670,ERS2318673,ERS2318676"
            } ]
          } ]
        }, {
          "accno" : "source_1",
          "type" : "Characteristics Table",
          "attributes" : [ {
            "name" : "individual",
            "value" : "2"
          }, {
            "name" : "No. of Samples",
            "value" : "3",
            "valqual" : [ {
              "name" : "url",
              "value" : "https://www.ebi.ac.uk/ena/browser/view/ERS2318671,ERS2318674,ERS2318677"
            } ]
          } ]
        }, {
          "accno" : "source_2",
          "type" : "Characteristics Table",
          "attributes" : [ {
            "name" : "individual",
            "value" : "3"
          }, {
            "name" : "No. of Samples",
            "value" : "3",
            "valqual" : [ {
              "name" : "url",
              "value" : "https://www.ebi.ac.uk/ena/browser/view/ERS2318672,ERS2318675,ERS2318678"
            } ]
          } ]
        } ] ]
      } ]
    }, {
      "accno" : "s-assays-data-E-MTAB-6607",
      "type" : "Assays and Data",
      "attributes" : [ {
        "name" : "Assay count",
        "value" : "9"
      }, {
        "name" : "Technology",
        "value" : "Sequencing assay"
      }, {
        "name" : "Assay by Molecule",
        "value" : "RNA assay"
      } ],
      "subsections" : [ {
        "accno" : "mt-E-MTAB-6607",
        "type" : "MAGE-TAB Files",
        "files" : [ [ {
          "path" : "E-MTAB-6607.idf.txt",
          "size" : 4812,
          "attributes" : [ {
            "name" : "Type",
            "value" : "IDF File"
          }, {
            "name" : "Format",
            "value" : "tab-delimited text"
          }, {
            "name" : "Description",
            "value" : "Investigation Design Format (IDF)"
          } ],
          "type" : "file"
        }, {
          "path" : "E-MTAB-6607.sdrf.txt",
          "size" : 12763,
          "attributes" : [ {
            "name" : "Type",
            "value" : "SDRF File"
          }, {
            "name" : "Format",
            "value" : "tab-delimited text"
          }, {
            "name" : "Description",
            "value" : "Sample and Data Relationship Format (SDRF)"
          } ],
          "type" : "file"
        } ] ]
      } ]
    }, {
      "accno" : "score-E-MTAB-6607",
      "type" : "MINSEQE Score",
      "attributes" : [ {
        "name" : "Exp. Design",
        "value" : "-"
      }, {
        "name" : "Processed",
        "value" : "-"
      }, {
        "name" : "Variables",
        "value" : "*"
      }, {
        "name" : "Protocols",
        "value" : "*"
      }, {
        "name" : "Raw",
        "value" : "*"
      } ]
    } ]
  },
  "type" : "submission"
}