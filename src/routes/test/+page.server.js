export const actions = {
    test: async ({ request }) => {
        const data = await request.formData();
        const message = data.get('message');
        
        if (!message) {
            return {
                error: 'Message is required'
            };
        }
        
        return {
            success: true,
            message: `Received: ${message}`
        };
    }
};