from rest_framework.views import APIView
from rest_framework.response import Response

from app.services.chat_service import ask

class ChatAPI(APIView):

    def post(self, request):
        question = request.data.get("question")

        if not question:
            return Response({"error": "Question required"}, status=400)

        answer = ask(question)

        return Response({
            "question": question,
            "answer": answer
        })