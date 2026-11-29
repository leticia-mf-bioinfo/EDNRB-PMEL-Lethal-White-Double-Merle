from Bio import SeqIO
from Bio.Align import PairwiseAligner

def calcular_identidade(arquivo1, arquivo2):
    seq1 = str(SeqIO.read(arquivo1, "fasta").seq)
    seq2 = str(SeqIO.read(arquivo2, "fasta").seq)

    aligner = PairwiseAligner()
    aligner.mode = 'global'
    alinhamento = aligner.align(seq1, seq2)[0]
    alinhamento = aligner.align(seq1, seq2)[0]
    print(alinhamento)
    seq_a = str(alinhamento[0])
    seq_b = str(alinhamento[1])

    iguais = sum(1 for a, b in zip(seq_a, seq_b) if a == b)
    diferentes = sum(1 for a, b in zip (seq_a, seq_b) if a != b)
    gaps = sum(1 for a, b in zip (seq_a,  seq_b) if a == '-' or b == '-')
    substituicoes = diferentes - gaps
    total = len(seq_a)
    identidade = iguais / total * 100
    perc_substituicoes = substituicoes / total * 100
    perc_gaps = gaps / total * 100

    print(f"{arquivo1} vs {arquivo2}")
    print(f"Iguais: {iguais} de {total}")
    print(f"Diferentes: {diferentes} de {total}")
    print(f"Gaps: {gaps} de {total}")
    print(f"Substituicoes: {substituicoes} de {total}")
    print(f"Identidade: {identidade:.2f}%")
    print(f"Substituicoes: {substituicoes} de {total} ({perc_substituicoes:.2f}%)")
    print(f"Gaps: {gaps} de {total} ({perc_gaps: .2f}%)")
    for pos, (a, b) in enumerate(zip(seq_a, seq_b), start=1):
        if a != b and a != "-" and b != "-":
            print(f"Posicao {pos}: {a} -> {b}")
    print("---")

calcular_identidade("PMEL_cao.fasta", "PMEL_cavalo.fasta")
calcular_identidade("EDNRB_cao.fasta", "EDNRB_cavalo.fasta")
