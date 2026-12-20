class Solution:
    def decodeString(self, s: str) -> str:
        # Se numero, pegar numero inteiro
        # abriu colchetes -> guarda a string corrente, o k 
        # Se fecha colchetes -> multiplicar o ultimo k com a string corrente e somar com a string anterior
        # Se string -> vai armazenando
        # axb3[z]4[c]
        # s = axb
        # k = 3
        # transforma k em int, joga k na pilha, joga s em outra pilha
        # s = z
        # multiplicar s por k.pop() somar ao s.pop()
        # retorna s

        c_s = ""
        s_stack = []
        k = 0
        k_stack = []

        for c in s:
            if c.isdigit():
                k = k * 10 + int(c)
            elif c == "[":
                s_stack.append(c_s)
                c_s = ""
                k_stack.append(k)
                k = 0
            elif c == "]":
                c_s *= k_stack.pop()
                c_s = s_stack.pop() + c_s
            else:
                c_s += c
        return c_s