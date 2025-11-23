<script lang="ts">
  import data from './assets/job-questions.json';
  import Card from './components/Card/Card.svelte';
  import Timer from './components/Timer/Timer.svelte';
  import SessionConnection from './utils/websocket/SessionConnection';
  const questions = data?.questions || [];
  const answer = data?.answer || undefined;

  let playerName = $state('');
  let notificationMessage = $state('');

  let joinConfirmed = $state(false);
  let userInput = $state('');
  let pauseTimer = $state(true);
  let answerCorrect = $state(false);
  let initialTime = $state();

  const notify = (message: string, indefinite = false) => {
    notificationMessage = message;
    if (indefinite) {
      return;
    }
    setTimeout(() => {
      notificationMessage = '';
    }, 5000);
  }

  const session = new SessionConnection(
    {
      onMessageReceive(event) {
        const jsonResponse = JSON.parse(event.data);
        if (jsonResponse.joiner) {
          notify(`${jsonResponse.joiner} has joined the game!`);
        }

        if (jsonResponse.gameStarted) {
          if (!jsonResponse.gameEnded) {
            pauseTimer = false;
          }
        }

        if (jsonResponse.timeLeft) {
          initialTime = jsonResponse.timeLeft;
        }

        if (jsonResponse.startGame) {
          pauseTimer = false;
        }

        if (jsonResponse.endGame) {
          pauseTimer = true;
          if (jsonResponse.winner) {
            const message = jsonResponse.winner === playerName ? 'You won!' : `${jsonResponse.winner} won!`;
            notify(message, true);
          }
        }
      },
      onWebsocketOpen() {
        console.log('Connected to WebSocket server!');
      },
    }
  )

  const validateAnswer = () => {
    if (userInput.trim().toLowerCase() !== answer?.trim().toLowerCase()) {
      return;
    }
    answerCorrect = true;
    session.endGame(playerName);
  };

  const joinSession = () => {
    session.join(playerName);
    joinConfirmed = true;
  }

  const disableInGameInteraction = $derived(pauseTimer);
</script>

<main>
  {#if notificationMessage}
      <h3>{notificationMessage}</h3>
  {/if}
  <div class="misc-container">
    <label for="name-input-text">Your name:</label>
    <input id="name-input-text" type="text" onchange={(e) => {playerName = e.currentTarget.value}} />
    <button onclick={joinSession}>Join</button>
    <Timer startTimer={!pauseTimer} timeInSeconds={initialTime} onFinish={() => notify('Aw, shucks! Looks like nobody won :(', true)} />
    <button onclick={session.startGame} disabled={!joinConfirmed}>Start</button>
    <label for="job-input-text">What job do you think it is?</label>
    <input type="text" id="job-input-text" value={userInput} onchange={(e) => {userInput = e.currentTarget.value}} disabled={disableInGameInteraction} />
    <button onclick={validateAnswer} disabled={disableInGameInteraction}>Is this the job?</button>
  </div>
  <div class="questions-container">
    {#each questions as question}
      <Card text={question.question} hiddenText={question.answer} disabled={disableInGameInteraction} hideMainText={disableInGameInteraction} />
    {/each}
  </div>
</main>
<footer>
  <p>This site is an independently created, fan-made adaptation of Max Klymenko’s show entitled "Career Ladder". It is intended solely for non-commercial use. I am not responsible for, nor can I be held liable for, any unauthorized or commercial use by third parties.</p>
</footer>

<style>
  .questions-container {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    justify-content: center;
  }

  .misc-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    margin-bottom: 24px;
  }

  footer {
    border-top: solid 1px grey;
  }

  main {
    padding: 24px 0;
  }
</style>
