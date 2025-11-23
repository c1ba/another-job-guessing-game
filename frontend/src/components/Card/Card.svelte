<script lang="ts">
    let {text, hiddenText, hideMainText = false, disabled = false} = $props();

    let showHiddenText = $state(false);

    const showText = () => {
        showHiddenText = true;
    }
</script>

<button onclick={showText} class={!showHiddenText ? 'hide-overflow' : ''} disabled={disabled}>
    <p class={`card-text ${hideMainText ? 'hidden-text' : ''}`}>{text}</p>
    <p class={`${!showHiddenText ? 'hidden-text' : ''}`}>{hiddenText}</p>
</button>
<style>
    button {
        background-color: white;
        color: black;
        width: 350px;
        height: 250px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-between;
        transition: color 0.3s ease-in-out,
                    background-color 0.3s ease-in-out,
                    border-color 0.3s ease-in-out;
    }

    button:disabled {
        background-color: grey;
        cursor: default;
    }

    button:disabled:hover {
        border-color: transparent;
    }

    p {
        opacity: 1;
        transition: opacity 0.3s ease-in-out;
    }

    .hide-overflow {
        overflow-y: hidden;
    }

    .card-text {
        font-size: 1.25rem;
    }

    .hidden-text {
        opacity: 0;
    }
</style>