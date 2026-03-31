import nltk
import spacy

nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

def print_sentence_tokens(tk):
    tc = 1
    print('Total sentence tokens: ', len(tk))
    for token in tk[:3]:
        print("Token #", tc, ":", token)
        tc += 1
    print("[...]\n")

def main():
    # Memórias Póstumas de Brás Cubas - Machado de Assis
    sample_text_pt = """
    Algum tempo hesitei se devia abrir estas memórias pelo princípio ou pelo fim, isto é, se poria em primeiro lugar o meu nascimento ou a minha morte. Suposto o uso vulgar seja começar pelo nascimento, duas considerações me levaram a adotar diferente método: a primeira é que eu não sou propriamente um autor defunto, mas um defunto autor, para quem a campa foi outro berço; a segunda é que o escrito ficaria assim mais galante e mais novo. Moisés, que também contou a sua morte, não a pôs no intróito, mas no cabo: diferença radical entre este livro e o Pentateuco.
    Dito isto, expirei às duas horas da tarde de uma sexta-feira do mês de agosto de 1869, na minha bela chácara de Catumbi. Tinha uns sessenta e quatro anos, rijos e prósperos, era solteiro, possuía cerca de trezentos contos e fui acompanhado ao cemitério por onze amigos. Onze amigos! Verdade é que não houve cartas nem anúncios. Acresce que chovia — peneirava uma chuvinha miúda, triste e constante, tão constante e tão triste, que levou um daqueles fiéis da última hora a intercalar esta engenhosa ideia no discurso que proferiu à beira de minha cova: — "Vós, que o conhecestes, meus senhores, vós podeis dizer comigo que a natureza parece estar chorando a perda irreparável de um dos mais ilustres caracteres que tem honrado a humanidade. Este ar sombrio, estas gotas do céu, aquelas nuvens escuras que cobrem o azul como um crepe funéreo, tudo isso é a dor crua e má que lhe rói à natureza as mais íntimas entranhas; tudo isso é um sublime louvor ao nosso ilustre finado."
    Bom e fiel amigo! Não, não me arrependo das vinte apólices que lhe deixei. E foi assim que cheguei à cláusula dos meus dias; foi assim que me encaminhei para o undiscovered country de Hamlet, sem as ânsias nem as dúvidas do moço príncipe, mas pausado e trôpego, como quem se retira tarde do espetáculo. Tarde e aborrecido. Viram-me ir umas nove ou dez pessoas, entre elas três senhoras, minha irmã Sabina, casada com o Cotrim, a filha, um lírio do vale, e... Tenham paciência! daqui a pouco lhes direi quem era a terceira senhora. Contentem-se de saber que essa anônima, ainda que não parenta, padeceu mais do que as parentas. É verdade, padeceu mais. 
    """

    print(f"Tamanho do texto: {len(sample_text_pt)} caracteres.\n")

    print("--- 1. Tokenização por Sentenças (NLTK) ---")
    nltk_sent_tokenizer = nltk.sent_tokenize
    sentence_tokens = nltk_sent_tokenizer(text=sample_text_pt, language='portuguese')
    print_sentence_tokens(sentence_tokens)

    print("--- 2. Tokenização por Palavras (NLTK) ---")
    default_nltk_word_tokenizer = nltk.word_tokenize
    word_tokens = default_nltk_word_tokenizer(sample_text_pt, language='portuguese')
    print('Total word tokens: ', len(word_tokens))
    print("Primeiros 30 word tokens: \n", word_tokens[:30])
    print("\n")

    print("--- 3. Demonstração Prática de POS Tags (spaCy) ---")
    nlp = spacy.load('pt_core_news_sm')
    
    primeira_sentenca = sentence_tokens[0]
    documento_analisado = nlp(primeira_sentenca)
    
    print(f"Frase analisada: '{primeira_sentenca}'\n")
    
    tags_encontradas = {}
    
    for token in documento_analisado:
        if token.pos_ not in tags_encontradas and token.pos_ not in ['PUNCT', 'SPACE']:
            tags_encontradas[token.pos_] = token.text
        
        if len(tags_encontradas) == 5:
            break

    for tag, palavra in tags_encontradas.items():
        print(f"Palavra: ({palavra:^10}) | POS TAG: ({tag:^5}) -> ", end="")
        
        if tag == "DET": print("Determinante (Artigo/Pronome)")
        elif tag == "NOUN": print("Substantivo")
        elif tag == "VERB": print("Verbo")
        elif tag == "SCONJ": print("Conjunção Subordinativa")
        elif tag == "PRON": print("Pronome")
        elif tag == "ADP": print("Adposição (Preposição)")
        elif tag == "ADJ": print("Adjetivo")
        else: print("Outra classe gramatical")

if __name__ == "__main__":
    main()