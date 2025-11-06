import urllib.request
import urllib.parse
import json
import sys

API_CONVERT = "https://api.exchangerate.host/convert"

def converter_usd_para_brl(amount):
    params = urllib.parse.urlencode({"from": "USD", "to": "BRL", "amount": amount})
    url = f"{API_CONVERT}?{params}"
    with urllib.request.urlopen(url, timeout=10) as resp:
        data = json.load(resp)
    # 'result' contém o valor convertido
    return data.get("result")

def main():
    try:
        entrada = input("Valor em USD: ").strip().replace(",", ".")
        amount = float(entrada)
    except Exception:
        print("Entrada inválida.")
        sys.exit(1)

    try:
        convertido = converter_usd_para_brl(amount)
        if convertido is None:
            raise ValueError("Resposta da API inválida.")
        print(f"USD {amount:.2f} = BRL {convertido:.2f}")
    except Exception as e:
        print("Erro ao obter cotação:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()