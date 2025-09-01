document.addEventListener('DOMContentLoaded', function() {
    const generateBtn = document.getElementById('generateBtn');
    const copyBtn = document.getElementById('copyBtn');
    const messageOutput = document.getElementById('messageOutput');
    
    generateBtn.addEventListener('click', generateMessage);
    copyBtn.addEventListener('click', copyToClipboard);
    
    // Add status message element
    const statusDiv = document.createElement('div');
    statusDiv.id = 'statusMessage';
    statusDiv.style.marginTop = '10px';
    statusDiv.style.padding = '10px';
    statusDiv.style.borderRadius = '5px';
    document.querySelector('.form-container').appendChild(statusDiv);
    
    function showStatus(message, isError = false) {
        statusDiv.textContent = message;
        statusDiv.style.backgroundColor = isError ? '#ffebee' : '#e7f3ff';
        statusDiv.style.color = isError ? '#c62828' : '#0066cc';
        
        if (!isError) {
            setTimeout(() => {
                statusDiv.textContent = '';
            }, 3000);
        }
    }
    
    async function generateMessage() {
        const userProfile = document.getElementById('userProfile').value;
        const matchProfile = document.getElementById('matchProfile').value;
        const conversationContext = document.getElementById('conversationContext').value;
        const tone = document.getElementById('tone').value;
        
        // Validate required field
        if (!matchProfile.trim()) {
            showStatus('Please provide information about your match', true);
            return;
        }
        
        // Show loading state
        generateBtn.textContent = 'Generating...';
        generateBtn.disabled = true;
        messageOutput.textContent = 'Crafting your perfect message...';
        showStatus('Generating your message...');
        
        try {
            const response = await fetch('http://localhost:5000/api/generate-message', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    userProfile,
                    matchProfile,
                    conversationContext,
                    tone
                })
            });
            
            // Check if response is OK
            if (!response.ok) {
                const errorText = await response.text();
                throw new Error(`Server error: ${response.status} - ${errorText}`);
            }
            
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }
            
            messageOutput.textContent = data.message;
            copyBtn.classList.remove('hidden');
            showStatus('Message generated successfully!');
            
        } catch (error) {
            console.error('Error details:', error);
            showStatus('Sorry, something went wrong. Please try again.', true);
            messageOutput.textContent = 'Error: Could not generate message. Please check if the server is running.';
        } finally {
            generateBtn.textContent = 'Generate Message';
            generateBtn.disabled = false;
        }
    }
    
    function copyToClipboard() {
        const text = messageOutput.textContent;
        navigator.clipboard.writeText(text).then(() => {
            const originalText = copyBtn.textContent;
            copyBtn.textContent = 'Copied!';
            setTimeout(() => {
                copyBtn.textContent = originalText;
            }, 2000);
        });
    }
    
    // Test connection on load
    async function testConnection() {
        try {
            const response = await fetch('http://localhost:5000/api/health');
            if (response.ok) {
                const data = await response.json();
                showStatus(`Connected to server. API key configured: ${data.api_key_configured}`);
            }
        } catch (error) {
            showStatus('Cannot connect to server. Make sure the backend is running on port 5000.', true);
        }
    }
    
    testConnection();
});