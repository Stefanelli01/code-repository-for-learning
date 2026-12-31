public class main {

    // Este arquivo é apenas para fins de estudo, não possui nenhuma funcionalidade.
    // Aqui possuem exemplos

    public static void main(String[] args) {
        
        // 1. Primitivos: == comparação de valores

        int a = 10;
        int b = 10;
        System.out.println(a == b); // Verificar a saída no console, deve retornar true pois os valores primitivos são iguais.



        // 2. Objetos: == comparação de referências

        String s1 = "Java";
        String s2 = "Java";
        System.out.println(s1 == s2); // Verificar a saída no console, deve retornar false pois os endereços são diferentes na heap
        System.out.println(s1.equals(s2)); // Verificar a saída no console, deve retornar true pois o conteudo de texto é o mesmo.


    }
        
}

// 3. Classe própria sem sobrescrever equals/hashCode

public class Cliente {
    private String cpf;
    public Cliente(String cpf) {
        this.cpf = cpf;
    }
}
    
Cliente c1 = new Cliente("12345678900");
Cliente c2 = new Cliente("12345678900");
System.out.println(c1.equals(c2));