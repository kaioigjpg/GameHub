
import json
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Jogo


@csrf_exempt
def lista_cria_jogos(request):
    if request.method == 'GET':
        jogos = Jogo.objects.all()

        dados = []
        for jogo in jogos:
            dados.append({
                'id': jogo.id,
                'nome': jogo.nome,
                'plataforma': jogo.plataforma,
                'ano': jogo.ano,
                'zerado': jogo.zerado
            })

        return JsonResponse(dados, safe=False)

    elif request.method == 'POST':
        try:
            dados = json.loads(request.body)

            nome = dados.get('nome')
            plataforma = dados.get('plataforma')
            ano = dados.get('ano')
            zerado = dados.get('zerado', False)

            if not nome or not plataforma or not ano:
                return JsonResponse(
                    {'erro': 'Preencha todos os campos obrigatórios.'},
                    status=400
                )

            jogo = Jogo.objects.create(
                nome=nome,
                plataforma=plataforma,
                ano=ano,
                zerado=zerado
            )

            return JsonResponse({
                'id': jogo.id,
                'nome': jogo.nome,
                'plataforma': jogo.plataforma,
                'ano': jogo.ano,
                'zerado': jogo.zerado
            }, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'erro': 'JSON inválido.'}, status=400)

    return JsonResponse({'erro': 'Método não permitido.'}, status=405)


@csrf_exempt
def detalhe_jogo(request, id):
    try:
        jogo = Jogo.objects.get(id=id)
    except Jogo.DoesNotExist:
        return JsonResponse({'erro': 'Jogo não encontrado.'}, status=404)

    if request.method == 'GET':
        dados = {
            'id': jogo.id,
            'nome': jogo.nome,
            'plataforma': jogo.plataforma,
            'ano': jogo.ano,
            'zerado': jogo.zerado
        }

        return JsonResponse(dados)

    elif request.method == 'PUT':
        try:
            dados = json.loads(request.body)

            nome = dados.get('nome')
            plataforma = dados.get('plataforma')
            ano = dados.get('ano')
            zerado = dados.get('zerado')

            if not nome or not plataforma or not ano or zerado is None:
                return JsonResponse(
                    {'erro': 'Preencha todos os campos obrigatórios.'},
                    status=400
                )

            jogo.nome = nome
            jogo.plataforma = plataforma
            jogo.ano = ano
            jogo.zerado = zerado
            jogo.save()

            return JsonResponse({
                'id': jogo.id,
                'nome': jogo.nome,
                'plataforma': jogo.plataforma,
                'ano': jogo.ano,
                'zerado': jogo.zerado
            }, status=200)

        except json.JSONDecodeError:
            return JsonResponse({'erro': 'JSON inválido.'}, status=400)

    elif request.method == 'DELETE':
        jogo.delete()
        return HttpResponse(status=204)

    return JsonResponse({'erro': 'Método não permitido.'}, status=405)

def pagina_inicial(request):
    return render(request, 'index.html')
