namespace PresentationLab
{
    public sealed class PresentationFacts
    {
        public int ConfirmedHits { get; private set; }
        public int ConfirmedRewards { get; private set; }
        public bool StoryCommitted { get; private set; }
        public bool UnlockPending { get; private set; }
        public bool DoorUnlocked { get; private set; }

        public void ConfirmHit() => ConfirmedHits++;
        public void ConfirmReward() => ConfirmedRewards++;
        public void CommitStory() => StoryCommitted = true;
        public void BeginUnlock() => UnlockPending = true;

        public void CompleteUnlock()
        {
            if (!UnlockPending) return;
            UnlockPending = false;
            DoorUnlocked = true;
        }

        // These operations also serve explicit world/story reset flows.
        public void CancelUnlock() => UnlockPending = false;
        public void ResetStory() => StoryCommitted = false;
    }
}
