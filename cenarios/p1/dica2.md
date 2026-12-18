**O que está errado**

O laço duplo é O(n²): para cada pedido, o script varre **todos** os outros. A
conta em si é simples (quantos valores são maiores); o que custa é repetir a
varredura pedido a pedido, em Python puro. O resultado está certo — só é lento.
