'use client';

import { useState, useRef, KeyboardEvent } from 'react';
import { Badge } from '../ui/badge';
import { Input } from '../ui/input';

interface TagsInputProps {
  value: string;
  onChange: (value: string) => void;
  className?: string;
}

export function TagsInput({ value, onChange, className }: TagsInputProps) {
  const [inputValue, setInputValue] = useState('');
  const inputRef = useRef<HTMLInputElement>(null);

  // Parse tags from the value string (comma-separated)
  const tags = value ? value.split(',').map(tag => tag.trim()).filter(tag => tag) : [];

  const addTag = (tag: string) => {
    if (tag.trim() && !tags.includes(tag.trim())) {
      const newTags = [...tags, tag.trim()];
      onChange(newTags.join(','));
      setInputValue('');
    }
  };

  const removeTag = (tagToRemove: string) => {
    const newTags = tags.filter(tag => tag !== tagToRemove);
    onChange(newTags.join(','));
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' || e.key === ',' || e.key === ' ') {
      e.preventDefault();
      if (inputValue.trim() && !tags.includes(inputValue.trim())) {
        addTag(inputValue.trim());
      }
    } else if (e.key === 'Backspace' && !inputValue && tags.length > 0) {
      // Remove last tag when backspace is pressed with empty input
      removeTag(tags[tags.length - 1]);
    }
  };

  return (
    <div className={`space-y-2 ${className}`}>
      <div className="flex flex-wrap gap-2 mb-2">
        {tags.map((tag, index) => (
          <Badge key={index} variant="secondary" className="flex items-center gap-1">
            {tag}
            <button
              type="button"
              onClick={() => removeTag(tag)}
              className="ml-1 text-xs rounded-full hover:bg-gray-300 dark:hover:bg-gray-600"
            >
              ×
            </button>
          </Badge>
        ))}
      </div>
      <Input
        ref={inputRef}
        value={inputValue}
        onChange={(e) => setInputValue(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder="Type a tag and press Enter..."
        className="w-full"
      />
      <p className="text-xs text-gray-500 dark:text-gray-400">
        Separate tags with commas, Enter, or space
      </p>
    </div>
  );
}