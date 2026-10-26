namespace PresentationLab
{
    public sealed class CombatPresentation
    {
        private readonly PresentationFacts facts;
        private readonly CueChannels cues;
        public bool IsCasting { get; private set; }

        public CombatPresentation(PresentationFacts facts, CueChannels cues)
        {
            this.facts = facts;
            this.cues = cues;
        }

        public void BeginCast()
        {
            IsCasting = true;
            cues.Request("cast-motion");
            cues.Request("cast-audio");
        }

        public void OnCastAnimationEnded()
        {
            IsCasting = false;
            cues.Request("hit-confirmed");
            cues.Request("impact-audio");
        }

        // Caller supplies this only after an actual hit is confirmed.
        public void OnHitConfirmed()
        {
            facts.ConfirmHit();
            cues.Request("impact-audio");
        }
    }
}
