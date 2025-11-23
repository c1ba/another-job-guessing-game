export const calculateDisplayTime = (totalSeconds: number) => {
    const hours = Math.floor(totalSeconds / 3600);
    const minutes = Math.floor((totalSeconds % 3600) / 60);
    const seconds = totalSeconds % 60;

    return { hours: hours >= 10 ? `${hours}` : `0${hours}`, minutes: minutes >= 10 ? `${minutes}` : `0${minutes}`, seconds: seconds >= 10 ? `${seconds}` : `0${seconds}` };
}