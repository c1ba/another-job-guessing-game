async def send_to_all_clients(connected_clients, data, excluded_websocket = None):
    for client in connected_clients:
        if client != excluded_websocket:
            await client.send_json(data)
            print(f"< Forwarded: {data}")