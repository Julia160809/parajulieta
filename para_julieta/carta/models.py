from django.db import models


class Remetente(models.Model):
    nome = models.CharField(max_length=100, null=False, blank = False)
    idade=models.IntegerField(null=False, blank=False)
    

class Destinatario(models.Model):
    nome = models.CharField(max_length=100, null=False, blank = False)
    idade=models.IntegerField(null=False, blank=False)
    

class Despedida(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

class Amor(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

class Aniversario(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()  

class Convite(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

class Agradecimento(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

class Desculpa(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

class BoasVindas(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

class Condolencias(models.Model):
    remetente= models.ForeignKey(Remetente, on_delete=models.CASCADE)
    destinatario= models.ForeignKey(Destinatario, on_delete=models.CASCADE)
    texto_mensagem= models.TextField()

# Create your models here.
