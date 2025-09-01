/**
 * Reusable Delete Confirmation Modal Component
 * Uses glass-style modal with theme compatibility
 */

import * as React from 'react';
import { X, AlertTriangle } from 'lucide-react';
import { cn } from '@/lib/utils';

export interface DeleteConfirmationModalProps {
  isOpen: boolean;
  onClose: () => void;
  onConfirm: () => void;
  title?: string;
  description?: string;
  itemName?: string;
  isLoading?: boolean;
  className?: string;
}

export function DeleteConfirmationModal({
  isOpen,
  onClose,
  onConfirm,
  title = "Delete Confirmation",
  description = "Are you sure you want to delete this item? This action cannot be undone.",
  itemName,
  isLoading = false,
  className
}: DeleteConfirmationModalProps) {
  const handleConfirm = React.useCallback(() => {
    if (!isLoading) {
      onConfirm();
    }
  }, [onConfirm, isLoading]);

  const handleKeyDown = React.useCallback((e: React.KeyboardEvent) => {
    if (e.key === 'Escape') {
      onClose();
    } else if (e.key === 'Enter' && !isLoading) {
      handleConfirm();
    }
  }, [onClose, handleConfirm, isLoading]);

  const handleOverlayClick = React.useCallback((e: React.MouseEvent) => {
    // Prevent event bubbling to parent elements
    e.preventDefault();
    e.stopPropagation();
    onClose();
  }, [onClose]);

  const handleContentClick = React.useCallback((e: React.MouseEvent) => {
    // Prevent event bubbling to parent elements
    e.preventDefault();
    e.stopPropagation();
  }, []);

  // Don't render if not open
  if (!isOpen) return null;

  return (
    <div 
      className="modalOverlay" 
      onClick={handleOverlayClick}
      onMouseDown={(e) => e.stopPropagation()}
      onMouseUp={(e) => e.stopPropagation()}
    >
      <div 
        className={cn("modalContent", className)}
        onClick={handleContentClick}
        onKeyDown={handleKeyDown}
        tabIndex={-1}
      >
        {/* Header */}
        <div className="modalHeader">
          <h2 className="modalTitle">{title}</h2>
          <button
            type="button"
            onClick={onClose}
            className="closeButton"
            aria-label="Close modal"
            disabled={isLoading}
          >
            <X />
          </button>
        </div>

        {/* Body */}
        <div className="modalBody">
          <div className="modalSection">
            <div className="flex items-center gap-3 p-4 bg-red-50/80 dark:bg-red-950/20 border border-red-200/60 dark:border-red-800/30 rounded-lg backdrop-blur-sm">
              <AlertTriangle className="h-5 w-5 text-red-600 dark:text-red-400 flex-shrink-0" />
              <div className="flex-1">
                <p className="modalText font-medium text-red-900 dark:text-red-200">
                  This action cannot be undone
                </p>
                <p className="modalDescription text-red-700 dark:text-red-300 mt-1">
                  {description}
                </p>
                {itemName && (
                  <p className="modalText font-semibold text-red-900 dark:text-red-200 mt-2">
                    Item: <span className="font-normal">{itemName}</span>
                  </p>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="modalFooter">
          <button
            type="button"
            onClick={onClose}
            className="secondaryButton"
            disabled={isLoading}
          >
            Cancel
          </button>
          <button
            type="button"
            onClick={handleConfirm}
            className="dangerButton"
            disabled={isLoading}
          >
            {isLoading ? (
              <div className="flex items-center gap-2">
                <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                Deleting...
              </div>
            ) : (
              'Delete'
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
