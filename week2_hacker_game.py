{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyNpLgqgilh4fAVaU0V+jSrS",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/lavanyahany642010/python-learning-journey/blob/main/week2_hacker_game.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "secret_pin = 64\n",
        "attempts = 6\n",
        "while attempts > 0:\n",
        "    guess = int(input(\"enter a num guess\"))\n",
        "    if guess == secret_pin :\n",
        "       print(\"ACCES GPANTED!\")\n",
        "       break\n",
        "    elif guess < secret_pin :\n",
        "         print(\"HINT : HIGHER!\")\n",
        "         attempts = attempts - 1\n",
        "         print(\"Attempts_left: \" + str(attempts))\n",
        "    else:\n",
        "        print(\"HINT : LOWER!\")\n",
        "        attempts == attempts - 1\n",
        "        print(\"Attempts_left: \" +str(attempts))\n",
        "if attempts ==0:\n",
        "   print(\"SYSTEM LOCKED! GAME OVER\")\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "E9PpQSwTK9Oe",
        "outputId": "ae5b59cc-8138-4f20-e2c0-5c706f73e05b"
      },
      "execution_count": 12,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "enter a num guess65\n",
            "HINT : LOWER!\n",
            "Attempts_left: 6\n",
            "enter a num guess32\n",
            "HINT : HIGHER!\n",
            "Attempts_left: 5\n",
            "enter a num guess62\n",
            "HINT : HIGHER!\n",
            "Attempts_left: 4\n",
            "enter a num guess13\n",
            "HINT : HIGHER!\n",
            "Attempts_left: 3\n",
            "enter a num guess87\n",
            "HINT : LOWER!\n",
            "Attempts_left: 3\n",
            "enter a num guess64\n",
            "ACCES GPANTED!\n"
          ]
        }
      ]
    }
  ]
}