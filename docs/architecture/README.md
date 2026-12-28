# Solana on Android

The [Colosseum connector](https://github.com/srsanchezsol/Solda/blob/3b47b1ea130a6d1222d052743dd6356b556c3326/Assets/script/SolanaWalletConnect.cs) opened a Phantom browser link. The development version asks a wallet for an account through the Solana Unity SDK on Devnet. Players can also start a local Guest adventure.

```mermaid
flowchart LR
    T[Opening V3] --> G[Play as Guest]
    G --> L[Local save]
    T --> C[Connect Wallet]
    C --> A[Android Mobile Wallet Adapter]
    A -->|Devnet account| V{Still the active request?}
    V -->|Yes| S[Connected session]
    V -->|No| X[Discard late reply]
    A -->|Decline or timeout| T
```

## Review the implementation

The following snapshot comes from the development project. The Unity files in this branch still represent the May baseline. The title controller checks the active request again before accepting the address. Closing the connection invalidates pending requests. A wallet login alone does not prove hardware ownership or grant a device reward. A physical wallet session remains a device test.

<details>
<summary>Read the development adapter in C#</summary>

```csharp
using System.Threading.Tasks;
using Solana.Unity.SDK;
using UnityEngine;

// One adapter per attempt. A late result must never replace a newer session.
public sealed class SolanaWalletConnect : MonoBehaviour
{
    private SolanaWalletAdapter session;
    ulong generation;
    public string Address => session?.Account?.PublicKey?.ToString();

    public async Task<bool> TryConnectAsync()
    {
        var request = ++generation;
        var options = new SolanaWalletAdapterOptions
        {
            solanaMobileWalletAdapterOptions = new SolanaMobileWalletAdapterOptions
            {
                name = "SOLDA",
                identityUri = "https://github.com/srsanchezsol/Solda",
                iconUri = "/favicon.ico",
                keepConnectionAlive = false
            }
        };
        var candidate = new SolanaWalletAdapter(options, RpcCluster.DevNet);
        var login = candidate.Login();
        if (await Task.WhenAny(login, Task.Delay(60000)) != login)
        {
            // This SDK exposes no cancellation token. Observe late failures only.
            _ = ObserveExpiredLogin(login);
            return false;
        }

        var account = await login;
        if (!this || generation != request || !isActiveAndEnabled || account?.PublicKey == null)
            return false;

        session = candidate;
        return true;
    }

    private static async Task ObserveExpiredLogin(Task login)
    {
        try { await login; }
        catch (System.Exception) { /* Expired requests cannot change the UI. */ }
    }

    public void Disconnect()
    {
        ++generation;
        var previous = session;
        session = null;
        previous?.Logout();
    }

    private void OnDestroy() => Disconnect();
}

```

</details>

## Device acceptance test

1. Start Guest with no wallet connected. Save and resume the coastal route.
2. On Android, select Connect Wallet, decline the request and return to Guest.
3. Allow a request to expire, then start another. Check that the earlier reply cannot replace the current session.
4. Approve a Devnet connection and disconnect. Record the device model, app version and result without including wallet identifiers.
