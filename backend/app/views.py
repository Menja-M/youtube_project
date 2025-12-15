from django.shortcuts import render
from django.http import JsonResponse
from . import constants
from .manager import Manager

from pprint import pprint


class ManagerController:
    
    @staticmethod
    def main(request):
        manager = Manager(constants.ROOT_PATH)
        response = {}
        response['success'] = True
        response['data'] = manager.getFormatedElements()
        if request.method == "GET":
            path = request.GET.get('path')
            try:
                if not path or path=='':
                    raise ValueError("Le chemin est vide.")
                manager = Manager(path)
                response['success'] = True
                response['data'] = manager.getFormatedElements()
                return JsonResponse(response)
            except Exception as e:
                response['success'] = False
                response['data'] = {}
                response['message'] = f"Erreur: {e}"
                return JsonResponse(response)
        return JsonResponse(response)


        
