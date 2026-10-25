using System;
public enum PickupResult { Rejected, Stored, Applied }
public sealed class PickupLogic
{
    public int SuccessfulPickups { get; private set; }
    public PickupResult LastResult { get; private set; }
    public event Action<PickupResult> PickupCompleted;
    public void CompletePickup(PickupResult result)
    {
        LastResult = result;
        if (result != PickupResult.Rejected) SuccessfulPickups++;
        PickupCompleted?.Invoke(result);
    }
}
