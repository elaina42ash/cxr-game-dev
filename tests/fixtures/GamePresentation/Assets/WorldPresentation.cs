namespace PresentationLab
{
    public sealed class WorldPresentation
    {
        private readonly PresentationFacts facts;
        private readonly CueChannels cues;
        public bool LocalLamp { get; private set; }

        public WorldPresentation(PresentationFacts facts, CueChannels cues)
        {
            this.facts = facts;
            this.cues = cues;
        }

        public void OnWorldResultChanged()
        {
            LocalLamp = facts.DoorUnlocked;
            if (LocalLamp) cues.Request("unlock-result");
        }

        public void Restore()
        {
            LocalLamp = facts.DoorUnlocked;
            if (LocalLamp) cues.Request("unlock-result");
        }

        public void OnDisable()
        {
            LocalLamp = false;
            facts.CancelUnlock();
        }
    }
}
