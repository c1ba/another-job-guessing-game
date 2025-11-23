import json

import aiohttp
from aiohttp import web
from datetime import datetime

from utils.websocket import send_to_all_clients

class WebSocket:

    connected_clients = set()
    players_names = []
    game_started = False
    game_ended = False
    start_time = None

    async def on_ws_connection(self, request):
        # Upgrade the HTTP connection to WebSocket
        websocket = web.WebSocketResponse()
        await websocket.prepare(request)

        # Register the new client
        self.connected_clients.add(websocket)
        try:
            # Send the needed data when joining to the newly connected client
            time_left = 120
            if self.start_time is not None and self.game_ended == False:
                now = datetime.now().replace(microsecond=0)
                time_difference = (now - self.start_time).total_seconds()
                time_left = 120 if self.start_time is None else 120 - time_difference
            await websocket.send_json({'players': self.players_names, 'gameStarted': self.game_started, 'gameEnded': self.game_ended, 'timeLeft': time_left if self.game_ended == False else 0})

            while True:
                # Receive a message from the client
                message = await websocket.receive()

                # Read the payload from the newly connected websocket.
                # If it contains the new player's name and that name does not already exist, notify all the other clients of the newly joined player
                if message.type == aiohttp.WSMsgType.TEXT:
                    data = json.loads(message.data)
                    print(f"< Received: {data}")
                    
                    await self.handle_player_join(received_data=data, excluded_websocket=websocket)
                    await self.handle_game_start(received_data=data)
                    await self.handle_game_end(received_data=data)
                elif message.type == aiohttp.WSMsgType.ERROR:
                    print(f"WebSocket error: {websocket.exception()}")

        except aiohttp.WSClientError as e:
            print(f"Connection closed with error: {e}")
        finally:
            # Unregister the client when it disconnects
            self.connected_clients.remove(websocket)
            print("Connection closed")

        return websocket
    
    
    async def handle_player_join(self, received_data, excluded_websocket = None):
        if 'playerName' in received_data:
            new_player_name = received_data['playerName']
            if new_player_name not in self.players_names:
                self.players_names.append(new_player_name)
                # Forward the updated player list to all connected clients, except the newly connected client
                await send_to_all_clients(connected_clients=self.connected_clients, data={'players': self.players_names, 'joiner': new_player_name}, excluded_websocket=excluded_websocket)


    async def handle_game_start(self, received_data):
        if 'startGame' in received_data:
            self.game_started = True
            self.start_time = datetime.now().replace(microsecond=0)
            await send_to_all_clients(connected_clients=self.connected_clients, data={'startGame': True if self.game_ended == False else False}) 


    async def handle_game_end(self, received_data):
        if 'endGame' in received_data:
            self.game_ended = True
            winner_name = received_data['winner'] if 'winner' in received_data else None
            await send_to_all_clients(connected_clients=self.connected_clients, data={'endGame': True, 'winner': winner_name if self.is_player_connected(winner_name) else ''})
            

    def is_player_connected(self, player_name = None):
        if player_name is None:
            return False
        
        return player_name in self.players_names