<script lang="ts">
    import {calculateDisplayTime} from './utils';
    let {timeInSeconds, startTimer = true, onFinish = undefined} = $props();
    const pauseTimer = $derived(!startTimer || false);

    let remainingTime = $derived(timeInSeconds);

    const timerInterval = setInterval(() => {
        if (remainingTime === 0) {
            clearInterval(timerInterval);
            onFinish?.();
            return;
        }

        if (pauseTimer) {
            return;
        }

        remainingTime -=1;
    }, 1000);

    const displayTime = $derived(calculateDisplayTime(remainingTime));
</script>
<p>
    {#if parseInt(displayTime.hours, 10) > 0}
        {displayTime.hours}:
    {/if}
    {#if parseInt(displayTime.minutes, 10) > 0}
        {displayTime.minutes}:
    {/if}
    {displayTime.seconds}
</p>
<style>
    p {
        font-size: 1.5rem;
        font-weight: 600;
    }
</style>