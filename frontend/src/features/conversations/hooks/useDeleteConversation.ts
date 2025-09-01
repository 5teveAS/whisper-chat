/**
 * Hook for deleting conversations
 * Only available for super admins
 */

import { useMutation, useQueryClient } from '@tanstack/react-query';
import { toast } from '@/components/feedback/Toast';
import { ConversationsApi } from '../api/conversationsApi';
import { conversationQueryKeys } from './useConversations';

export function useDeleteConversation() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: async (conversationId: string) => {
      return await ConversationsApi.deleteConversation(conversationId);
    },
    onSuccess: (data, conversationId) => {
      // Invalidate conversations list
      queryClient.invalidateQueries({
        queryKey: conversationQueryKeys.lists(),
      });

      // Invalidate conversation stats
      queryClient.invalidateQueries({
        queryKey: conversationQueryKeys.stats(),
      });

      // Remove the deleted conversation from cache
      queryClient.removeQueries({
        queryKey: conversationQueryKeys.detail(conversationId),
      });

      // Show success toast
      toast.success('Conversation deleted successfully');
      
      console.log(`✅ Conversation ${conversationId} deleted successfully`);
    },
    onError: (error, conversationId) => {
      console.error(`❌ Failed to delete conversation ${conversationId}:`, error);
      
      // Show error toast
      toast.error(
        error instanceof Error 
          ? error.message 
          : 'Failed to delete conversation. Please try again.'
      );
    },
  });
}
