from django.db import models

# Create your models here.

class Quiz(models.Model):
    title = models.CharField(max_length=450)
    image = models.ImageField( upload_to='media', blank=True, null=True)

    Question1=models.CharField(max_length=250)
    q1_op1 = models.CharField(max_length=50)
    q1_op2 =models.CharField(max_length=50)
    q1_op3 =models.CharField(max_length=50)
    ans_1 = models.CharField(max_length=50,null=True)

    Question2 =models.CharField(max_length=250)
    q2_op1 = models.CharField(max_length=50)
    q2_op2 =models.CharField(max_length=50)
    q2_op3 =models.CharField(max_length=50)
    ans_2 = models.CharField(max_length=50,null=True)

    

    Question3 =models.CharField(max_length=250)
    q3_op1 = models.CharField(max_length=50)
    q3_op2 =models.CharField(max_length=50)
    q3_op3 =models.CharField(max_length=50)
    ans_3 = models.CharField(max_length=50,null=True)


    Question4 =models.CharField(max_length=250)
    q4_op1 = models.CharField(max_length=50)
    q4_op2 =models.CharField(max_length=50)
    q4_op3 =models.CharField(max_length=50)
    ans_4 = models.CharField(max_length=50,null=True)


    Question5 =models.CharField(max_length=250)
    q5_op1 = models.CharField(max_length=50)
    q5_op2 =models.CharField(max_length=50)
    q5_op3 =models.CharField(max_length=50)
    ans_5 = models.CharField(max_length=50,null=True)

    def __str__(self):
        return self.title
    