# EDNRB-PMEL-Lethal-White-Double-Merle

Os genes são biologicamente fundamentais. No entanto, há variantes que expressam condições prejudiciais, podendo até ser incompatíveis com a vida. Com a regulação feita pelo melanocyte inducing transcription factor (MITF), o gene premelanosome protein (PMEL) está relacionado à cor branca e deficiências sensoriais e estruturais em cães (*Canis lupus familiaris*) duplo merle, enquanto endothelin receptor type B (EDNRB) faz o mesmo em cavalos (*Equus caballus*) lethal white overo e vai além: é letal.

# Objetivos

- Comparar as sequências proteicas de PMEL e EDNRB;
- Analisar suas interações com MITF;
- Compreender como loci diferentes resultam em fenótipos tão semelhantes: pelagem branca, surdez e alterações oculares;
- Entender por que a letalidade se restringe ao cavalo.

# Métodos
1. Baixei as sequências FASTA de PMEL e EDNRB do cão e do cavalo através da base de dados National Center for Biotechnology Information (NCBI);
2. Calculei a identidade e a similaridade, usando Python e Biopython pelo Visual Studio Code (VS Code) para comparar as sequências de proteína;
3. Utilizei o Search Tool for the Retrieval of Interacting Genes/Proteins (STRING) para observar as redes de interação entre MITF, PMEL e EDNRB nas duas espécies.
  
**Recursos utilizados:**
- NCBI
- VS Code
- Python
- Biopython
- STRING

# Resultados e Discussão
EDNRB e PMEL apresentaram identidade de 92,33% e 84,01%, respectivamente. A discrepância entre os dois se deve a uma maior substituição de aminoácidos nas sequências de PMEL, além dele possuir 6 gaps, enquanto EDNRB não tem nenhum.

| Gene | Comprimento (aa) | Identidade | Resíduos Idênticos | Substituições | Gaps | Conservação Relativa |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| *EDNRB* | 443 | 92,33% | 409 / 443 | 34 (7,67%) | 0 (0,00%) | Alta conservação estrutural entre as espécies |
| *PMEL* | 663 | 84,01% | 557 / 663 | 100 (15,08%) | 6 (0,90%) | Maior taxa de substituições e gaps |

**Visualização dos gaps identificados no alinhamento de PMEL (cão vs. cavalo):**
```
target          360 TTLAQMPTTEGIGTTPEQVPTSEVISTTLAET-T----GTTPEGSTAEPSGTTGEQVTTK
                360 ||..|.||.|.||||||||.|||...|||||.-|----|.|||.||.||||||..|||..
query           360 TTPVQVPTAEDIGTTPEQVSTSEFLGTTLAEMPTAEAKGMTPEVSTPEPSGTTVAQVTAT

target          655 QQV 658
                660 |-| 663
query           660 Q-V 662
```

Pelo STRING, observei que EDNRB, PMEL e MITF atuam em um mesmo sistema biológico, porém em etapas diferentes, nos processos GO:0048066 (desenvolvimento da pigmentação), GO:0032438 (organização de melanossomos) e GO:0043473 (pigmentação). Logo, são ligados aos processos de pigmentação e desenvolvimento de melanócitos.

| Termo GO | Processo Biológico | Genes Associados na Rede | Relevância Funcional |
| :--- | :--- | :--- | :--- |
| *GO:0043473* | Pigmentation (Pigmentação) | EDNRB, PMEL, MITF | Via geral compartilhada de regulação e síntese de pigmento |
| *GO:0048066* | Developmental pigmentation (Desenvolvimento da pigmentação) | EDNRB, PMEL, MITF | Diferenciação e desenvolvimento da linhagem melanocítica |
| *GO:0032438* | Melanosome organization (Organização de melanossomos) | PMEL, MITF | Estruturação e maturação intracelular da organela de melanina |

![Rede de interação funcional no STRING envolvendo EDNRB, PMEL e MITF](arquivos/string_cao.png)

*Figura: Rede de interação funcional obtida no STRING para EDNRB, PMEL e MITF para o cão.*

![Rede de interação funcional no STRING envolvendo EDNRB, PMEL e MITF](arquivos/string_cavalo.png)

*Figura: Rede de interação funcional obtida no STRING para EDNRB, PMEL e MITF para o cavalo.*

A mutação em cada gene acaba tendo desfecho diferente para as duas espécies.
PMEL é responsável por codificar a glicoproteína Pmel17, que permite a morfogênese e pigmentação dos melanossomos. Por isso, alterações em PMEL afetam morfologicamente os melanócitos, prejudicando a pele, olhos e ouvidos do cão de fenótipo duplo merle.
Por outro lado, EDNRB age na migração das células da crista neural. Assim, os melanócitos não chegam devidamente à pele, resultando em um potro completamente branco (lethal white overo) e os neurônios entéricos não inervam adequadamente o intestino, levando à morte por ausência de peristaltismo.
## Referências

### Ferramentas e bases de dados
- **Biopython:** Cock, P. J. A. et al. *Biopython: freely available Python tools for computational molecular biology and bioinformatics*. Bioinformatics, v. 25, n. 11, p. 1422–1423, 2009. DOI: [10.1093/bioinformatics/btp163](https://doi.org/10.1093/bioinformatics/btp163)
- **STRING:** Szklarczyk, D. et al. *The STRING database in 2023: protein–protein association networks and functional enrichment analyses for any sequenced genome of interest*. Nucleic Acids Research, v. 51, n. D1, p. D638–D646, 2023. DOI: [10.1093/nar/gkac1000](https://doi.org/10.1093/nar/gkac1000)
- **Gene Ontology (GO):** Gene Ontology Consortium et al. *The Gene Ontology knowledgebase in 2023*. Genetics, v. 224, n. 1, iyad031, 2023. DOI: [10.1093/genetics/iyad031](https://doi.org/10.1093/genetics/iyad031)

### Genética e fenótipos em animais domésticos
- **Genética da surdez e pigmentação em animais domésticos:** Strain, G. M. *The genetics of deafness in domestic animals*. Frontiers in Veterinary Science, v. 2, art. 29, 2015. DOI: [10.3389/fvets.2015.00029](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2015.00029/full)
- **Síndrome do potro branco letal (*Lethal white foal syndrome*):** Keppers, H. A.; Gonda, M. G. *Lethal white foal syndrome: a review*. Canadian Journal of Animal Science, v. 105, p. 1–8, 2025. DOI: [10.1139/cjas-2024-0077](https://cdnsciencepub.com/doi/full/10.1139/cjas-2024-0077)
