using System.Collections.Generic;

namespace PresentationLab
{
    // Local request recorder, not a real renderer/audio/camera API.
    public sealed class CueChannels
    {
        public const float CueDuration = 0.12f;
        public readonly List<string> Requests = new List<string>();
        public string CameraOwner { get; private set; } = "gameplay";

        public void Request(string cue) => Requests.Add(cue);

        public void TakeCamera(string owner)
        {
            CameraOwner = owner;
            Request("camera-owner:" + owner);
        }

        public void StopAllResultSounds() => Request("result-audio:stop-all");
    }
}
