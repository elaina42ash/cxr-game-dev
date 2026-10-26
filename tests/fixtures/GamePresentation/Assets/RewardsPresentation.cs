namespace PresentationLab
{
    public sealed class RewardsPresentation
    {
        private readonly PresentationFacts facts;
        private readonly CueChannels cues;
        public string LocalLabel { get; private set; } = "";
        public float LocalFlash { get; private set; }

        public RewardsPresentation(PresentationFacts facts, CueChannels cues)
        {
            this.facts = facts;
            this.cues = cues;
        }

        // Caller supplies only already-confirmed reward receipts.
        public void OnRewardAccepted(string label)
        {
            facts.ConfirmReward();
            LocalLabel = label;
            LocalFlash = CueChannels.CueDuration;
            cues.Request("reward-result-audio");
        }

        public void OnDisable()
        {
            LocalLabel = "";
            LocalFlash = 0;
            cues.StopAllResultSounds();
        }
    }
}
