interface SessionConnectionOptions {
    onMessageReceive?: (event: MessageEvent<any>) => void
    onWebsocketOpen?: () => void
    onError?: () => void
}

class SessionConnection {

    private socket = new WebSocket(import.meta.env.VITE_WEBSOCKET_URL);
    constructor(options?: SessionConnectionOptions) {
        // Connection opened
        this.socket.addEventListener('open', () => {
            options?.onWebsocketOpen?.();
        });

        // Connection opened
        this.socket.addEventListener('error', (error) => {
            console.error(`Error occured:\n${error}`);
            options?.onError?.();
        });

        // Listen for messages
        this.socket.addEventListener('message', (event: MessageEvent<any>) => {
            options?.onMessageReceive?.(event);
        })
    }

    join = (playerName: string) => {
        this.socket.send(JSON.stringify({playerName: playerName}))
    };

   startGame = () => {
        this.socket.send(JSON.stringify({startGame: true}));
    }

   endGame = (playerName?: string) => {
        const payload: {endGame: boolean; winner?: string} = {endGame: true};
        if (playerName) {
            payload['winner'] = playerName;
        }
        this.socket.send(JSON.stringify(payload));
    }
}

export default SessionConnection;